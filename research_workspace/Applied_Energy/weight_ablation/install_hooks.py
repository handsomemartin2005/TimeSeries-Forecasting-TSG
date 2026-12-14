"""Idempotent, backed-up opt-in integration into the local Aurora source."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path(r'D:\PyCharmPojects\Agno_prediction')
HERE = Path(__file__).resolve().parent


def main():
    files = {
        'model': ROOT/'teamC_aurora/aurora/modeling_aurora.py',
        'trainer': ROOT/'teamC_aurora/trainer/hf_trainer.py',
        'dataset': ROOT/'teamC_aurora/utils/pretrain_dataset.py',
    }
    backup = HERE/'source_backup'
    backup.mkdir(exist_ok=True)
    manifest = {}
    for name, path in files.items():
        text = path.read_text(encoding='utf-8')
        if 'POSITION_WEIGHT_ABLATION' in text:
            continue
        saved = backup/(name+'.py')
        if saved.exists():
            raise RuntimeError(f'Backup exists but integration marker absent: {path}')
        shutil.copy2(path,saved)
        old = text
        if name == 'model':
            text = text.replace('from .flow_loss import FlowLoss',
                'from .flow_loss import FlowLoss\nfrom .weighted_point_loss import sample_weighted_point_loss  # POSITION_WEIGHT_ABLATION',1)
            # Only the public prediction model's forward has loss_masks.
            text = text.replace('        loss_masks: Optional[torch.FloatTensor] = None,',
                '        robust_weight: Optional[torch.FloatTensor] = None,\n        prediction_head: str = "flow",\n        loss_masks: Optional[torch.FloatTensor] = None,',1)
            anchor = '            point_loss = _safe_filtered_mean(reco_loss_all, eps) + _safe_filtered_mean(fore_loss_all, eps)'
            assert anchor in text
            text = text.replace(anchor,
                '            if robust_weight is None:\n    '+anchor+'\n'
                '            else:\n'
                '                if float(os.getenv("AURORA_FLOW_LOSS_WEIGHT", "1.0")) != 0.0:\n'
                '                    raise ValueError("Weighted point-loss ablation requires AURORA_FLOW_LOSS_WEIGHT=0")\n'
                '                point_loss = sample_weighted_point_loss(reco_loss_all, fore_loss_all, robust_weight, eps)',1)
            anchor = '        else:\n            predictions = self.flow_match.sample('
            assert anchor in text
            text = text.replace(anchor,
                '        elif prediction_head == "linear":\n'
                '            predictions = rearrange(self.linear_head(x_dec), "b n p -> b (n p)")[:, :max_output_length]\n'
                '            if revin:\n'
                '                predictions = predictions * stdev + means\n'
                '            predictions = predictions.unsqueeze(1)\n'
                +anchor,1)
            text = text.replace('        if not self.training:\n            import os',
                '        if not self.training and os.getenv("AURORA_DISABLE_EMBED_EXPORT", "0") != "1":\n            import os',1)
            # Inner import would make os local before its guard.
            text = text.replace(' != "1":\n            import os\n            import uuid', ' != "1":\n            import uuid',1)
        elif name == 'trainer':
            text = text.replace('            "input_ids",\n', '            "robust_weight",  # POSITION_WEIGHT_ABLATION\n            "input_ids",\n',1)
        else:
            # Existing callers opt in explicitly; default dataset contract unchanged.
            anchor = '        return {\n            "input_ids": torch.from_numpy(seq_x),'
            assert text.count(anchor)==1
            text = text.replace(anchor,
                '        weighted = {}  # POSITION_WEIGHT_ABLATION\n'
                '        if os.getenv("AURORA_WEIGHTED_LOSS", "0") == "1":\n'
                '            key = self.dates[x_end]\n'
                '            if key not in self.weights:\n'
                '                raise KeyError(f"Missing training weight for {key}")\n'
                '            weighted["robust_weight"] = torch.tensor(self.weights[key], dtype=torch.float32)\n'
                '        return {\n            **weighted,\n            "input_ids": torch.from_numpy(seq_x),',1)
        compile(text,str(path),'exec')
        path.write_text(text,encoding='utf-8')
        manifest[str(path)] = {'before':hashlib.sha256(old.encode()).hexdigest(),
                              'after':hashlib.sha256(text.encode()).hexdigest(),'backup':str(saved)}
    shutil.copy2(HERE/'weighted_loss.py',ROOT/'teamC_aurora/aurora/weighted_point_loss.py')
    if manifest:
        (HERE/'integration_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print(json.dumps(manifest,indent=2))

if __name__ == '__main__':
    main()
