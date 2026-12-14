# PPTX verification

- Final file: output/RMPF-Orion_方法逐步推导与符号讲解.pptx
- 76 slides:61 main discussion slides and15 appendix/reference slides. All76 have Chinese explanatory notes and source locations.
- Created with bundled first-party Artifact Tool JavaScript. Artifact Session authoring was attempted; persistent sync failed for the large deck at30+ slides (timeout/string-size limit). The complete deck was rebuilt through the documented local Artifact Tool path and verified by first-party re-import. Do not present the incomplete session state as the final deliverable.
- 40 native editable tables; editable text/equation text. Eight embedded source figure assets. Existing draw.io files were rendered natively and cropped by module; mathematical formulas are editable text rather than screenshots.
- Finalizer package integrity, geometry, heading-fit, declared font policy and native table checks passed with no findings. Artifact Tool re-import passed for76 slides.
- nature-paper2ppt audit:0 high-severity,0 medium-severity findings. Low-severity near-alignment reports concern intentionally offset chapter/body/symbol groups and were visually reviewed.
- Every slide rendered. Individual slides inspected at1280×720; affected slides rerendered after edits. Corrected orphan punctuation, line wrapping in numerical/code tables, dense acronym table (split into two pages), confusing Unicode d_beta used for BERT dimension (renamed dBERT), and gradient notation (explicit parameter partial derivatives).
- Recomputed the main toy calculations: second-difference absolute sum72, candidate crossoverlambda0.25, score0.2/2.4, weights0.904837/0.301194, weighted absolute loss2.412063, attention0.669762/0.330238 and its output, normalization and prototype aggregation.
- Scientific scope: manuscript formulas are the teaching spine. Standard Transformer/BERT/ViT/RevIN background is cited. Current local code observations are explicitly distinguished from experiment-locked implementation. Major known manuscript/code differences are retained as substantive content, not silently resolved.
- No experimental performance numbers were fabricated. Teaching examples are visibly labeled. No model training or source-code edits were performed.
- PowerPoint desktop rendering was not used. The verification is based on Artifact Tool full-slide rendering and PPTX structural/import checks; do not claim native PowerPoint UI inspection.

## Use
Read ordinary slides for the main explanation, open presenter notes for step-by-step narration and sources, and use appendix pages62–76 for follow-up questions. The checked output is the exported PPTX, not the partial live session.
