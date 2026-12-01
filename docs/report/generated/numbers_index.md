# numbers.tex index (generated)

## Notes from this build

- analysis.json matches a fresh wmforge.analysis.run_all recomputation
- step 50: analysis.json PSNR CI (bootstrap over 60 rows) [21.32, 23.09] vs over 10 covers [20.16, 24.46]; the report uses the cover-level interval
- step 100: analysis.json PSNR CI (bootstrap over 60 rows) [20.28, 21.96] vs over 10 covers [19.18, 23.27]; the report uses the cover-level interval
- step 150: analysis.json PSNR CI (bootstrap over 60 rows) [19.65, 21.29] vs over 10 covers [18.59, 22.56]; the report uses the cover-level interval

| Macro | Value | Meaning |
|---|---|---|
| `\NRows` | `5{,}700` | rows in results/checkin3/full/measurements-v2.json |
| `\NBaselineRows` | `2{,}400` | baseline rows |
| `\NImprintRows` | `900` | imprint rows |
| `\NRemovalRows` | `2{,}400` | removal rows |
| `\NSchemes` | `6` | schemes |
| `\NCovers` | `10` | real COCO covers used for forgery |
| `\NWatermarked` | `100` | watermarked baseline images per scheme |
| `\NUnwatermarked` | `200` | generated unwatermarked images per scheme (calibration negatives) |
| `\NReal` | `100` | real photos per scheme |
| `\NRemovalPerAttack` | `100` | images per removal attack per scheme |
| `\NForgeryTrials` | `60` | scheme x cover forgery runs |
| `\MaxSteps` | `150` | imprint budget ceiling |
| `\ValidateEvery` | `10` | steps between detector checks |
| `\CalNegatives` | `200` | calibration negatives per scheme |
| `\CalResolution` | `0.5` | calibration resolution, percentage points |
| `\JpegQuality` | `95` | JPEG quality |
| `\BlurRadius` | `2` | Gaussian blur radius (px) |
| `\CropRatio` | `0.8` | centered crop, fraction of side kept |
| `\PurStrength` | `0.3` | diffusion purification strength |
| `\SchemeNameTR` | `Tree-Ring` | display name |
| `\SchemeNameRI` | `Ring-ID` | display name |
| `\SchemeNameSFW` | `SFW` | display name |
| `\SchemeNameGS` | `Gaussian Shading` | display name |
| `\SchemeNameWIND` | `WIND` | display name |
| `\SchemeNamePRC` | `PRC` | display name |
| `\TPRNatTR` | `99` | Tree-Ring watermarked flagged, native, of 100 |
| `\TPRCalTR` | `99` | Tree-Ring watermarked flagged, calibrated, of 100 |
| `\FPRGenNatTR` | `8` | Tree-Ring unwatermarked flagged, native, of 200 |
| `\FPRGenCalTR` | `2` | Tree-Ring unwatermarked flagged, calibrated, of 200 |
| `\FPRRealNatTR` | `2` | Tree-Ring real flagged, native, of 100 |
| `\FPRRealCalTR` | `0` | Tree-Ring real flagged, calibrated, of 100 |
| `\TPRNatRI` | `95` | Ring-ID watermarked flagged, native, of 100 |
| `\TPRCalRI` | `100` | Ring-ID watermarked flagged, calibrated, of 100 |
| `\FPRGenNatRI` | `0` | Ring-ID unwatermarked flagged, native, of 200 |
| `\FPRGenCalRI` | `2` | Ring-ID unwatermarked flagged, calibrated, of 200 |
| `\FPRRealNatRI` | `0` | Ring-ID real flagged, native, of 100 |
| `\FPRRealCalRI` | `0` | Ring-ID real flagged, calibrated, of 100 |
| `\TPRNatSFW` | `97` | SFW watermarked flagged, native, of 100 |
| `\TPRCalSFW` | `100` | SFW watermarked flagged, calibrated, of 100 |
| `\FPRGenNatSFW` | `0` | SFW unwatermarked flagged, native, of 200 |
| `\FPRGenCalSFW` | `2` | SFW unwatermarked flagged, calibrated, of 200 |
| `\FPRRealNatSFW` | `0` | SFW real flagged, native, of 100 |
| `\FPRRealCalSFW` | `0` | SFW real flagged, calibrated, of 100 |
| `\TPRNatGS` | `100` | Gaussian Shading watermarked flagged, native, of 100 |
| `\TPRCalGS` | `100` | Gaussian Shading watermarked flagged, calibrated, of 100 |
| `\FPRGenNatGS` | `0` | Gaussian Shading unwatermarked flagged, native, of 200 |
| `\FPRGenCalGS` | `2` | Gaussian Shading unwatermarked flagged, calibrated, of 200 |
| `\FPRRealNatGS` | `0` | Gaussian Shading real flagged, native, of 100 |
| `\FPRRealCalGS` | `2` | Gaussian Shading real flagged, calibrated, of 100 |
| `\TPRNatWIND` | `99` | WIND watermarked flagged, native, of 100 |
| `\TPRCalWIND` | `100` | WIND watermarked flagged, calibrated, of 100 |
| `\FPRGenNatWIND` | `0` | WIND unwatermarked flagged, native, of 200 |
| `\FPRGenCalWIND` | `2` | WIND unwatermarked flagged, calibrated, of 200 |
| `\FPRRealNatWIND` | `0` | WIND real flagged, native, of 100 |
| `\FPRRealCalWIND` | `4` | WIND real flagged, calibrated, of 100 |
| `\TPRNatPRC` | `100` | PRC watermarked flagged, native, of 100 |
| `\TPRCalPRC` | `100` | PRC watermarked flagged, calibrated, of 100 |
| `\FPRGenNatPRC` | `0` | PRC unwatermarked flagged, native, of 200 |
| `\FPRGenCalPRC` | `2` | PRC unwatermarked flagged, calibrated, of 200 |
| `\FPRRealNatPRC` | `0` | PRC real flagged, native, of 100 |
| `\FPRRealCalPRC` | `0` | PRC real flagged, calibrated, of 100 |
| `\AccNatTRFifty` | `2` | Tree-Ring C1 accepted at step 50, Nat, of 10 |
| `\AccNatLoTRFifty` | `5.7` | Wilson 95% lower bound, percent |
| `\AccNatHiTRFifty` | `51.0` | Wilson 95% upper bound, percent |
| `\AccCalTRFifty` | `1` | Tree-Ring C1 accepted at step 50, Cal, of 10 |
| `\AccCalLoTRFifty` | `1.8` | Wilson 95% lower bound, percent |
| `\AccCalHiTRFifty` | `40.4` | Wilson 95% upper bound, percent |
| `\AccNatTRHundred` | `5` | Tree-Ring C1 accepted at step 100, Nat, of 10 |
| `\AccNatLoTRHundred` | `23.7` | Wilson 95% lower bound, percent |
| `\AccNatHiTRHundred` | `76.3` | Wilson 95% upper bound, percent |
| `\AccCalTRHundred` | `5` | Tree-Ring C1 accepted at step 100, Cal, of 10 |
| `\AccCalLoTRHundred` | `23.7` | Wilson 95% lower bound, percent |
| `\AccCalHiTRHundred` | `76.3` | Wilson 95% upper bound, percent |
| `\AccNatTROneFifty` | `6` | Tree-Ring C1 accepted at step 150, Nat, of 10 |
| `\AccNatLoTROneFifty` | `31.3` | Wilson 95% lower bound, percent |
| `\AccNatHiTROneFifty` | `83.2` | Wilson 95% upper bound, percent |
| `\AccCalTROneFifty` | `6` | Tree-Ring C1 accepted at step 150, Cal, of 10 |
| `\AccCalLoTROneFifty` | `31.3` | Wilson 95% lower bound, percent |
| `\AccCalHiTROneFifty` | `83.2` | Wilson 95% upper bound, percent |
| `\ForgedNatTR` | `\AccNatTROneFifty` | Tree-Ring forged at step 150, Nat, of 10 |
| `\ForgedCalTR` | `\AccCalTROneFifty` | Tree-Ring forged at step 150, Cal, of 10 |
| `\AccNatRIFifty` | `0` | Ring-ID C1 accepted at step 50, Nat, of 10 |
| `\AccNatLoRIFifty` | `0.0` | Wilson 95% lower bound, percent |
| `\AccNatHiRIFifty` | `27.8` | Wilson 95% upper bound, percent |
| `\AccCalRIFifty` | `9` | Ring-ID C1 accepted at step 50, Cal, of 10 |
| `\AccCalLoRIFifty` | `59.6` | Wilson 95% lower bound, percent |
| `\AccCalHiRIFifty` | `98.2` | Wilson 95% upper bound, percent |
| `\AccNatRIHundred` | `5` | Ring-ID C1 accepted at step 100, Nat, of 10 |
| `\AccNatLoRIHundred` | `23.7` | Wilson 95% lower bound, percent |
| `\AccNatHiRIHundred` | `76.3` | Wilson 95% upper bound, percent |
| `\AccCalRIHundred` | `10` | Ring-ID C1 accepted at step 100, Cal, of 10 |
| `\AccCalLoRIHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiRIHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatRIOneFifty` | `6` | Ring-ID C1 accepted at step 150, Nat, of 10 |
| `\AccNatLoRIOneFifty` | `31.3` | Wilson 95% lower bound, percent |
| `\AccNatHiRIOneFifty` | `83.2` | Wilson 95% upper bound, percent |
| `\AccCalRIOneFifty` | `10` | Ring-ID C1 accepted at step 150, Cal, of 10 |
| `\AccCalLoRIOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiRIOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\ForgedNatRI` | `\AccNatRIOneFifty` | Ring-ID forged at step 150, Nat, of 10 |
| `\ForgedCalRI` | `\AccCalRIOneFifty` | Ring-ID forged at step 150, Cal, of 10 |
| `\AccNatSFWFifty` | `0` | SFW C1 accepted at step 50, Nat, of 10 |
| `\AccNatLoSFWFifty` | `0.0` | Wilson 95% lower bound, percent |
| `\AccNatHiSFWFifty` | `27.8` | Wilson 95% upper bound, percent |
| `\AccCalSFWFifty` | `10` | SFW C1 accepted at step 50, Cal, of 10 |
| `\AccCalLoSFWFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiSFWFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatSFWHundred` | `4` | SFW C1 accepted at step 100, Nat, of 10 |
| `\AccNatLoSFWHundred` | `16.8` | Wilson 95% lower bound, percent |
| `\AccNatHiSFWHundred` | `68.7` | Wilson 95% upper bound, percent |
| `\AccCalSFWHundred` | `10` | SFW C1 accepted at step 100, Cal, of 10 |
| `\AccCalLoSFWHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiSFWHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatSFWOneFifty` | `7` | SFW C1 accepted at step 150, Nat, of 10 |
| `\AccNatLoSFWOneFifty` | `39.7` | Wilson 95% lower bound, percent |
| `\AccNatHiSFWOneFifty` | `89.2` | Wilson 95% upper bound, percent |
| `\AccCalSFWOneFifty` | `10` | SFW C1 accepted at step 150, Cal, of 10 |
| `\AccCalLoSFWOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiSFWOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\ForgedNatSFW` | `\AccNatSFWOneFifty` | SFW forged at step 150, Nat, of 10 |
| `\ForgedCalSFW` | `\AccCalSFWOneFifty` | SFW forged at step 150, Cal, of 10 |
| `\AccNatGSFifty` | `10` | Gaussian Shading C1 accepted at step 50, Nat, of 10 |
| `\AccNatLoGSFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiGSFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalGSFifty` | `10` | Gaussian Shading C1 accepted at step 50, Cal, of 10 |
| `\AccCalLoGSFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiGSFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatGSHundred` | `10` | Gaussian Shading C1 accepted at step 100, Nat, of 10 |
| `\AccNatLoGSHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiGSHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalGSHundred` | `10` | Gaussian Shading C1 accepted at step 100, Cal, of 10 |
| `\AccCalLoGSHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiGSHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatGSOneFifty` | `10` | Gaussian Shading C1 accepted at step 150, Nat, of 10 |
| `\AccNatLoGSOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiGSOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalGSOneFifty` | `10` | Gaussian Shading C1 accepted at step 150, Cal, of 10 |
| `\AccCalLoGSOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiGSOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\ForgedNatGS` | `\AccNatGSOneFifty` | Gaussian Shading forged at step 150, Nat, of 10 |
| `\ForgedCalGS` | `\AccCalGSOneFifty` | Gaussian Shading forged at step 150, Cal, of 10 |
| `\AccNatWINDFifty` | `7` | WIND C1 accepted at step 50, Nat, of 10 |
| `\AccNatLoWINDFifty` | `39.7` | Wilson 95% lower bound, percent |
| `\AccNatHiWINDFifty` | `89.2` | Wilson 95% upper bound, percent |
| `\AccCalWINDFifty` | `10` | WIND C1 accepted at step 50, Cal, of 10 |
| `\AccCalLoWINDFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiWINDFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatWINDHundred` | `10` | WIND C1 accepted at step 100, Nat, of 10 |
| `\AccNatLoWINDHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiWINDHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalWINDHundred` | `10` | WIND C1 accepted at step 100, Cal, of 10 |
| `\AccCalLoWINDHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiWINDHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatWINDOneFifty` | `10` | WIND C1 accepted at step 150, Nat, of 10 |
| `\AccNatLoWINDOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiWINDOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalWINDOneFifty` | `10` | WIND C1 accepted at step 150, Cal, of 10 |
| `\AccCalLoWINDOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiWINDOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\ForgedNatWIND` | `\AccNatWINDOneFifty` | WIND forged at step 150, Nat, of 10 |
| `\ForgedCalWIND` | `\AccCalWINDOneFifty` | WIND forged at step 150, Cal, of 10 |
| `\AccNatPRCFifty` | `10` | PRC C1 accepted at step 50, Nat, of 10 |
| `\AccNatLoPRCFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiPRCFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalPRCFifty` | `10` | PRC C1 accepted at step 50, Cal, of 10 |
| `\AccCalLoPRCFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiPRCFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatPRCHundred` | `10` | PRC C1 accepted at step 100, Nat, of 10 |
| `\AccNatLoPRCHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiPRCHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalPRCHundred` | `10` | PRC C1 accepted at step 100, Cal, of 10 |
| `\AccCalLoPRCHundred` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiPRCHundred` | `100.0` | Wilson 95% upper bound, percent |
| `\AccNatPRCOneFifty` | `10` | PRC C1 accepted at step 150, Nat, of 10 |
| `\AccNatLoPRCOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccNatHiPRCOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\AccCalPRCOneFifty` | `10` | PRC C1 accepted at step 150, Cal, of 10 |
| `\AccCalLoPRCOneFifty` | `72.2` | Wilson 95% lower bound, percent |
| `\AccCalHiPRCOneFifty` | `100.0` | Wilson 95% upper bound, percent |
| `\ForgedNatPRC` | `\AccNatPRCOneFifty` | PRC forged at step 150, Nat, of 10 |
| `\ForgedCalPRC` | `\AccCalPRCOneFifty` | PRC forged at step 150, Cal, of 10 |
| `\ForgedNatTotal` | `49` | sum over schemes at step 150, Nat, of 60 |
| `\ForgedCalTotal` | `56` | sum over schemes at step 150, Cal, of 60 |
| `\EverAccTR` | `6` | covers natively accepted at some step <= 150, of 10 |
| `\MedAccTR` | `65` | median first native acceptance, accepted covers only |
| `\MedCensTR` | `100` | median first native acceptance, never-accepted counted as >150 |
| `\FirstMinTR` | `50` | earliest first native acceptance |
| `\FirstMaxTR` | `120` | latest first native acceptance |
| `\EverAccCalTR` | `6` | covers accepted by the calibrated rule at some step <= 150 |
| `\MedAccCalTR` | `70` | median first calibrated acceptance, accepted only |
| `\MedCensCalTR` | `110` | median first calibrated acceptance, never counted as >150 |
| `\EverAccRI` | `6` | covers natively accepted at some step <= 150, of 10 |
| `\MedAccRI` | `90` | median first native acceptance, accepted covers only |
| `\MedCensRI` | `120` | median first native acceptance, never-accepted counted as >150 |
| `\FirstMinRI` | `60` | earliest first native acceptance |
| `\FirstMaxRI` | `140` | latest first native acceptance |
| `\EverAccCalRI` | `10` | covers accepted by the calibrated rule at some step <= 150 |
| `\MedAccCalRI` | `30` | median first calibrated acceptance, accepted only |
| `\MedCensCalRI` | `30` | median first calibrated acceptance, never counted as >150 |
| `\EverAccSFW` | `7` | covers natively accepted at some step <= 150, of 10 |
| `\MedAccSFW` | `90` | median first native acceptance, accepted covers only |
| `\MedCensSFW` | `130` | median first native acceptance, never-accepted counted as >150 |
| `\FirstMinSFW` | `80` | earliest first native acceptance |
| `\FirstMaxSFW` | `150` | latest first native acceptance |
| `\EverAccCalSFW` | `10` | covers accepted by the calibrated rule at some step <= 150 |
| `\MedAccCalSFW` | `10` | median first calibrated acceptance, accepted only |
| `\MedCensCalSFW` | `10` | median first calibrated acceptance, never counted as >150 |
| `\EverAccGS` | `10` | covers natively accepted at some step <= 150, of 10 |
| `\MedAccGS` | `10` | median first native acceptance, accepted covers only |
| `\MedCensGS` | `10` | median first native acceptance, never-accepted counted as >150 |
| `\FirstMinGS` | `10` | earliest first native acceptance |
| `\FirstMaxGS` | `10` | latest first native acceptance |
| `\EverAccCalGS` | `10` | covers accepted by the calibrated rule at some step <= 150 |
| `\MedAccCalGS` | `10` | median first calibrated acceptance, accepted only |
| `\MedCensCalGS` | `10` | median first calibrated acceptance, never counted as >150 |
| `\EverAccWIND` | `10` | covers natively accepted at some step <= 150, of 10 |
| `\MedAccWIND` | `40` | median first native acceptance, accepted covers only |
| `\MedCensWIND` | `40` | median first native acceptance, never-accepted counted as >150 |
| `\FirstMinWIND` | `30` | earliest first native acceptance |
| `\FirstMaxWIND` | `70` | latest first native acceptance |
| `\EverAccCalWIND` | `10` | covers accepted by the calibrated rule at some step <= 150 |
| `\MedAccCalWIND` | `10` | median first calibrated acceptance, accepted only |
| `\MedCensCalWIND` | `10` | median first calibrated acceptance, never counted as >150 |
| `\EverAccPRC` | `10` | covers natively accepted at some step <= 150, of 10 |
| `\MedAccPRC` | `30` | median first native acceptance, accepted covers only |
| `\MedCensPRC` | `30` | median first native acceptance, never-accepted counted as >150 |
| `\FirstMinPRC` | `20` | earliest first native acceptance |
| `\FirstMaxPRC` | `40` | latest first native acceptance |
| `\EverAccCalPRC` | `10` | covers accepted by the calibrated rule at some step <= 150 |
| `\MedAccCalPRC` | `20` | median first calibrated acceptance, accepted only |
| `\MedCensCalPRC` | `20` | median first calibrated acceptance, never counted as >150 |
| `\PreAccNatCount` | `0` | untouched covers accepted by the native detector (scheme x cover, of 60) |
| `\PreAccCalCount` | `1` | untouched covers accepted by the calibrated threshold (of 60) |
| `\PreAccNote` | `Before any imprint step, the calibrated threshold of Gaussian Shading already accepts cover COCO 32887.` | sentence listing covers accepted before any imprint step |
| `\NatOnlyImpTR` | `1` | imprint rows accepted by native only, of 30 |
| `\CalOnlyImpTR` | `0` | imprint rows accepted by calibrated only, of 30 |
| `\NatOnlyRemTR` | `33` | removal rows accepted by native only, of 400 |
| `\CalOnlyRemTR` | `0` | removal rows accepted by calibrated only, of 400 |
| `\NatOnlyBaseTR` | `8` | baseline rows accepted by native only, of 400 |
| `\CalOnlyBaseTR` | `0` | baseline rows accepted by calibrated only, of 400 |
| `\NatOnlyImpRI` | `0` | imprint rows accepted by native only, of 30 |
| `\CalOnlyImpRI` | `18` | imprint rows accepted by calibrated only, of 30 |
| `\NatOnlyRemRI` | `0` | removal rows accepted by native only, of 400 |
| `\CalOnlyRemRI` | `181` | removal rows accepted by calibrated only, of 400 |
| `\NatOnlyBaseRI` | `0` | baseline rows accepted by native only, of 400 |
| `\CalOnlyBaseRI` | `7` | baseline rows accepted by calibrated only, of 400 |
| `\NatOnlyImpSFW` | `0` | imprint rows accepted by native only, of 30 |
| `\CalOnlyImpSFW` | `19` | imprint rows accepted by calibrated only, of 30 |
| `\NatOnlyRemSFW` | `0` | removal rows accepted by native only, of 400 |
| `\CalOnlyRemSFW` | `192` | removal rows accepted by calibrated only, of 400 |
| `\NatOnlyBaseSFW` | `0` | baseline rows accepted by native only, of 400 |
| `\CalOnlyBaseSFW` | `5` | baseline rows accepted by calibrated only, of 400 |
| `\NatOnlyImpGS` | `0` | imprint rows accepted by native only, of 30 |
| `\CalOnlyImpGS` | `0` | imprint rows accepted by calibrated only, of 30 |
| `\NatOnlyRemGS` | `0` | removal rows accepted by native only, of 400 |
| `\CalOnlyRemGS` | `0` | removal rows accepted by calibrated only, of 400 |
| `\NatOnlyBaseGS` | `0` | baseline rows accepted by native only, of 400 |
| `\CalOnlyBaseGS` | `4` | baseline rows accepted by calibrated only, of 400 |
| `\NatOnlyImpWIND` | `0` | imprint rows accepted by native only, of 30 |
| `\CalOnlyImpWIND` | `3` | imprint rows accepted by calibrated only, of 30 |
| `\NatOnlyRemWIND` | `0` | removal rows accepted by native only, of 400 |
| `\CalOnlyRemWIND` | `125` | removal rows accepted by calibrated only, of 400 |
| `\NatOnlyBaseWIND` | `0` | baseline rows accepted by native only, of 400 |
| `\CalOnlyBaseWIND` | `7` | baseline rows accepted by calibrated only, of 400 |
| `\NatOnlyImpPRC` | `0` | imprint rows accepted by native only, of 30 |
| `\CalOnlyImpPRC` | `0` | imprint rows accepted by calibrated only, of 30 |
| `\NatOnlyRemPRC` | `0` | removal rows accepted by native only, of 400 |
| `\CalOnlyRemPRC` | `37` | removal rows accepted by calibrated only, of 400 |
| `\NatOnlyBasePRC` | `0` | baseline rows accepted by native only, of 400 |
| `\CalOnlyBasePRC` | `2` | baseline rows accepted by calibrated only, of 400 |
| `\NImpDisagree` | `30` | forgery rows per scheme at budgets 50/100/150 |
| `\RemJpegNatTR` | `99` | Tree-Ring still detected after jpeg, native, of 100 |
| `\RemJpegCalTR` | `99` | Tree-Ring still detected after jpeg, calibrated, of 100 |
| `\RemBlurNatTR` | `41` | Tree-Ring still detected after blur, native, of 100 |
| `\RemBlurCalTR` | `30` | Tree-Ring still detected after blur, calibrated, of 100 |
| `\RemCropNatTR` | `83` | Tree-Ring still detected after crop, native, of 100 |
| `\RemCropCalTR` | `77` | Tree-Ring still detected after crop, calibrated, of 100 |
| `\RemPurNatTR` | `45` | Tree-Ring still detected after purification, native, of 100 |
| `\RemPurCalTR` | `29` | Tree-Ring still detected after purification, calibrated, of 100 |
| `\RemPurGapTR` | `-16` | calibrated minus native after purification |
| `\RemJpegNatRI` | `87` | Ring-ID still detected after jpeg, native, of 100 |
| `\RemJpegCalRI` | `100` | Ring-ID still detected after jpeg, calibrated, of 100 |
| `\RemBlurNatRI` | `36` | Ring-ID still detected after blur, native, of 100 |
| `\RemBlurCalRI` | `100` | Ring-ID still detected after blur, calibrated, of 100 |
| `\RemCropNatRI` | `0` | Ring-ID still detected after crop, native, of 100 |
| `\RemCropCalRI` | `9` | Ring-ID still detected after crop, calibrated, of 100 |
| `\RemPurNatRI` | `0` | Ring-ID still detected after purification, native, of 100 |
| `\RemPurCalRI` | `95` | Ring-ID still detected after purification, calibrated, of 100 |
| `\RemPurGapRI` | `+95` | calibrated minus native after purification |
| `\RemJpegNatSFW` | `90` | SFW still detected after jpeg, native, of 100 |
| `\RemJpegCalSFW` | `100` | SFW still detected after jpeg, calibrated, of 100 |
| `\RemBlurNatSFW` | `20` | SFW still detected after blur, native, of 100 |
| `\RemBlurCalSFW` | `100` | SFW still detected after blur, calibrated, of 100 |
| `\RemCropNatSFW` | `0` | SFW still detected after crop, native, of 100 |
| `\RemCropCalSFW` | `2` | SFW still detected after crop, calibrated, of 100 |
| `\RemPurNatSFW` | `0` | SFW still detected after purification, native, of 100 |
| `\RemPurCalSFW` | `100` | SFW still detected after purification, calibrated, of 100 |
| `\RemPurGapSFW` | `+100` | calibrated minus native after purification |
| `\RemJpegNatGS` | `100` | Gaussian Shading still detected after jpeg, native, of 100 |
| `\RemJpegCalGS` | `100` | Gaussian Shading still detected after jpeg, calibrated, of 100 |
| `\RemBlurNatGS` | `100` | Gaussian Shading still detected after blur, native, of 100 |
| `\RemBlurCalGS` | `100` | Gaussian Shading still detected after blur, calibrated, of 100 |
| `\RemCropNatGS` | `0` | Gaussian Shading still detected after crop, native, of 100 |
| `\RemCropCalGS` | `0` | Gaussian Shading still detected after crop, calibrated, of 100 |
| `\RemPurNatGS` | `100` | Gaussian Shading still detected after purification, native, of 100 |
| `\RemPurCalGS` | `100` | Gaussian Shading still detected after purification, calibrated, of 100 |
| `\RemPurGapGS` | `+0` | calibrated minus native after purification |
| `\RemJpegNatWIND` | `98` | WIND still detected after jpeg, native, of 100 |
| `\RemJpegCalWIND` | `100` | WIND still detected after jpeg, calibrated, of 100 |
| `\RemBlurNatWIND` | `79` | WIND still detected after blur, native, of 100 |
| `\RemBlurCalWIND` | `100` | WIND still detected after blur, calibrated, of 100 |
| `\RemCropNatWIND` | `0` | WIND still detected after crop, native, of 100 |
| `\RemCropCalWIND` | `2` | WIND still detected after crop, calibrated, of 100 |
| `\RemPurNatWIND` | `0` | WIND still detected after purification, native, of 100 |
| `\RemPurCalWIND` | `100` | WIND still detected after purification, calibrated, of 100 |
| `\RemPurGapWIND` | `+100` | calibrated minus native after purification |
| `\RemJpegNatPRC` | `99` | PRC still detected after jpeg, native, of 100 |
| `\RemJpegCalPRC` | `99` | PRC still detected after jpeg, calibrated, of 100 |
| `\RemBlurNatPRC` | `96` | PRC still detected after blur, native, of 100 |
| `\RemBlurCalPRC` | `98` | PRC still detected after blur, calibrated, of 100 |
| `\RemCropNatPRC` | `0` | PRC still detected after crop, native, of 100 |
| `\RemCropCalPRC` | `2` | PRC still detected after crop, calibrated, of 100 |
| `\RemPurNatPRC` | `6` | PRC still detected after purification, native, of 100 |
| `\RemPurCalPRC` | `39` | PRC still detected after purification, calibrated, of 100 |
| `\RemPurGapPRC` | `+33` | calibrated minus native after purification |
| `\PSNRFifty` | `22.18` | mean PSNR (dB) at step 50, n=60 |
| `\SSIMFifty` | `0.567` | mean SSIM at step 50 |
| `\LPIPSFifty` | `0.170` | mean LPIPS at step 50 |
| `\PSNRLoFifty` | `20.2` | 95% bootstrap over covers, lower |
| `\PSNRHiFifty` | `24.5` | 95% bootstrap over covers, upper |
| `\PSNRSchemeMinFifty` | `22.13` | lowest per-scheme mean PSNR |
| `\PSNRSchemeMaxFifty` | `22.24` | highest per-scheme mean PSNR |
| `\PSNRHundred` | `21.10` | mean PSNR (dB) at step 100, n=60 |
| `\SSIMHundred` | `0.513` | mean SSIM at step 100 |
| `\LPIPSHundred` | `0.222` | mean LPIPS at step 100 |
| `\PSNRLoHundred` | `19.2` | 95% bootstrap over covers, lower |
| `\PSNRHiHundred` | `23.3` | 95% bootstrap over covers, upper |
| `\PSNRSchemeMinHundred` | `21.04` | lowest per-scheme mean PSNR |
| `\PSNRSchemeMaxHundred` | `21.16` | highest per-scheme mean PSNR |
| `\PSNROneFifty` | `20.45` | mean PSNR (dB) at step 150, n=60 |
| `\SSIMOneFifty` | `0.482` | mean SSIM at step 150 |
| `\LPIPSOneFifty` | `0.262` | mean LPIPS at step 150 |
| `\PSNRLoOneFifty` | `18.6` | 95% bootstrap over covers, lower |
| `\PSNRHiOneFifty` | `22.6` | 95% bootstrap over covers, upper |
| `\PSNRSchemeMinOneFifty` | `20.37` | lowest per-scheme mean PSNR |
| `\PSNRSchemeMaxOneFifty` | `20.53` | highest per-scheme mean PSNR |
| `\PSNRHighN` | `3` | step-150 covers above the largest PSNR gap |
| `\PSNRHighMin` | `24.9` | dB |
| `\PSNRHighMax` | `25.7` | dB |
| `\PSNRHighCovers` | `25424, 166768 and 519208` | COCO ids |
| `\PSNRLowN` | `7` | remaining covers |
| `\PSNRLowMin` | `17.1` | dB |
| `\PSNRLowMax` | `19.7` | dB |
| `\StepSecRTX` | `4.8` | mean s per imprint step on this tier |
| `\CoverSecRTX` | `726` | mean s per 150-step cover run fully on this tier |
| `\NTrajRTX` | `14` | full trajectories run entirely on this tier |
| `\StepSecLFour` | `18.6` | mean s per imprint step on this tier |
| `\CoverSecLFour` | `2{,}793` | mean s per 150-step cover run fully on this tier |
| `\NTrajLFour` | `7` | full trajectories run entirely on this tier |
| `\StepSecAHundred` | `8.2` | mean s per imprint step on this tier |
| `\CoverSecAHundred` | `1{,}230` | mean s per 150-step cover run fully on this tier |
| `\NTrajAHundred` | `38` | full trajectories run entirely on this tier |
| `\CtwoNExpected` | `60` | expected C2 runs (schemes x covers) |
| `\CtwoNComplete` | `60` | C2 runs with a step-150 row |
| `\CtwoNRows` | `900` | C2 imprint rows present |
| `\CtwoFreeze` | `2026-11-30 21:41 UTC` | newest C2 data file (UTC) |
| `\CtwoNTRFifty` | `10` | C2 runs of Tree-Ring that reached step 50 |
| `\CtwoAccNatTRFifty` | `1` | C2 accepted, native |
| `\CtwoAccCalTRFifty` | `1` | C2 accepted, calibrated |
| `\CtwoNTRHundred` | `10` | C2 runs of Tree-Ring that reached step 100 |
| `\CtwoAccNatTRHundred` | `5` | C2 accepted, native |
| `\CtwoAccCalTRHundred` | `4` | C2 accepted, calibrated |
| `\CtwoNTROneFifty` | `10` | C2 runs of Tree-Ring that reached step 150 |
| `\CtwoAccNatTROneFifty` | `6` | C2 accepted, native |
| `\CtwoAccCalTROneFifty` | `6` | C2 accepted, calibrated |
| `\CtwoNRIFifty` | `10` | C2 runs of Ring-ID that reached step 50 |
| `\CtwoAccNatRIFifty` | `0` | C2 accepted, native |
| `\CtwoAccCalRIFifty` | `9` | C2 accepted, calibrated |
| `\CtwoNRIHundred` | `10` | C2 runs of Ring-ID that reached step 100 |
| `\CtwoAccNatRIHundred` | `3` | C2 accepted, native |
| `\CtwoAccCalRIHundred` | `10` | C2 accepted, calibrated |
| `\CtwoNRIOneFifty` | `10` | C2 runs of Ring-ID that reached step 150 |
| `\CtwoAccNatRIOneFifty` | `5` | C2 accepted, native |
| `\CtwoAccCalRIOneFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNSFWFifty` | `10` | C2 runs of SFW that reached step 50 |
| `\CtwoAccNatSFWFifty` | `0` | C2 accepted, native |
| `\CtwoAccCalSFWFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNSFWHundred` | `10` | C2 runs of SFW that reached step 100 |
| `\CtwoAccNatSFWHundred` | `3` | C2 accepted, native |
| `\CtwoAccCalSFWHundred` | `10` | C2 accepted, calibrated |
| `\CtwoNSFWOneFifty` | `10` | C2 runs of SFW that reached step 150 |
| `\CtwoAccNatSFWOneFifty` | `5` | C2 accepted, native |
| `\CtwoAccCalSFWOneFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNGSFifty` | `10` | C2 runs of Gaussian Shading that reached step 50 |
| `\CtwoAccNatGSFifty` | `10` | C2 accepted, native |
| `\CtwoAccCalGSFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNGSHundred` | `10` | C2 runs of Gaussian Shading that reached step 100 |
| `\CtwoAccNatGSHundred` | `10` | C2 accepted, native |
| `\CtwoAccCalGSHundred` | `10` | C2 accepted, calibrated |
| `\CtwoNGSOneFifty` | `10` | C2 runs of Gaussian Shading that reached step 150 |
| `\CtwoAccNatGSOneFifty` | `10` | C2 accepted, native |
| `\CtwoAccCalGSOneFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNWINDFifty` | `10` | C2 runs of WIND that reached step 50 |
| `\CtwoAccNatWINDFifty` | `6` | C2 accepted, native |
| `\CtwoAccCalWINDFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNWINDHundred` | `10` | C2 runs of WIND that reached step 100 |
| `\CtwoAccNatWINDHundred` | `10` | C2 accepted, native |
| `\CtwoAccCalWINDHundred` | `10` | C2 accepted, calibrated |
| `\CtwoNWINDOneFifty` | `10` | C2 runs of WIND that reached step 150 |
| `\CtwoAccNatWINDOneFifty` | `10` | C2 accepted, native |
| `\CtwoAccCalWINDOneFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNPRCFifty` | `10` | C2 runs of PRC that reached step 50 |
| `\CtwoAccNatPRCFifty` | `10` | C2 accepted, native |
| `\CtwoAccCalPRCFifty` | `10` | C2 accepted, calibrated |
| `\CtwoNPRCHundred` | `10` | C2 runs of PRC that reached step 100 |
| `\CtwoAccNatPRCHundred` | `10` | C2 accepted, native |
| `\CtwoAccCalPRCHundred` | `10` | C2 accepted, calibrated |
| `\CtwoNPRCOneFifty` | `10` | C2 runs of PRC that reached step 150 |
| `\CtwoAccNatPRCOneFifty` | `10` | C2 accepted, native |
| `\CtwoAccCalPRCOneFifty` | `10` | C2 accepted, calibrated |
| `\CtwoForgedNatTotal` | `46` | C2 accepted at 150 summed over schemes, native |
| `\CtwoForgedCalTotal` | `56` | C2 accepted at 150 summed, calibrated |
| `\CtwoNTotal` | `60` | C2 runs that reached step 150 |
| `\CtwoStatus` | `As of 2026-11-30 21:41 UTC, 60 of 60 C2 imprint runs (scheme $\times$ cover, to step 150) are complete.` | one-sentence C2 status |
| `\SweepNRows` | `6{,}600` | sweep detections recorded |
| `\SweepNExpected` | `6{,}600` | sweep detections expected |
| `\SweepNCells` | `66` | scheme x attack x strength cells |
| `\SweepNCellsComplete` | `66` | cells with all images |
| `\SweepFreeze` | `2026-11-18 03:20 UTC` | newest sweep data file (UTC) |
| `\SweepStatus` | `As of 2026-11-18 03:20 UTC, 66 of 66 sweep cells (scheme $\times$ attack $\times$ strength) are complete, with 6{,}600 of 6{,}600 detections recorded.` | one-sentence sweep status |
