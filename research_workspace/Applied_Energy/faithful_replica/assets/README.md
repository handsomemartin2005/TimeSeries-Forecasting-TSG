# Reference assets

All assets in manifest.json are lossless local crops from the user-supplied reference image, used with the user's request to preserve detailed local imagery. No whole-diagram image is embedded as the finished diagram. Text, module boxes and connectors should be recreated separately.

## Image embedding
Native draw.io images must use style `image=data:image/png,<BASE64>;`, with NO `;base64` token inside the style. Confirmed by native DrawIO.exe export in test/comma.png. The normal data URI `data:image/png;base64,...` is misparsed by mxGraph's semicolon-delimited style and produces a broken-image placeholder (test/semicolon.png).

## Fidelity
The 7 tensor crops have transparent outside silhouettes to avoid visible rectangular backgrounds. All tensor interior source pixels are retained. Other local photo/plot/document cards preserve their complete original framing. The output plot x coordinates start at 1615 to exclude incoming arrowheads. Parent diagram should draw the connecting arrows separately.

All reference icons were available locally in the supplied figure; replacing them with unrelated Flaticon alternatives would reduce replication fidelity. No third-party assets were needed.
