# Public datasets

Good for research and for comparing methods. Not enough for a product, and often not allowed in one.

!!! warning "Check the licence first"
    Most of these datasets are for academic research and need a signed agreement. Commercial training usually needs separate permission. A model trained on them may carry the same limit.

## Phone and webcam images

<div class="pb-grid-table pb-grid-table--dense" markdown>

| Dataset | Year | People | Live / spoof | Attacks |
|---|---|---|---|---|
| [CASIA-MFSD](http://www.cbsr.ia.ac.cn/users/jjyan/ZHANG-ICB2012.pdf) | 2012 | 50 | 150 / 450 videos | Print, cut print, tablet |
| [Replay-Attack](http://publications.idiap.ch/downloads/papers/2012/Chingovska_IEEEBIOSIG2012_2012.pdf) | 2012 | 50 | 200 / 1,000 videos | Print, screens |
| [MSU-MFSD](http://biometrics.cse.msu.edu/Publications/Face/WenHanJain_FaceSpoofDetection_TIFS15.pdf) | 2014 | 35 | 70 / 210 videos | Print, tablet, phone |
| [Replay-Mobile](https://ieeexplore.ieee.org/document/7736936) | 2016 | 40 | 390 / 640 videos | Print, monitor |
| [OULU-NPU](https://ieeexplore.ieee.org/document/7961798) | 2017 | 55 | 990 / 3,960 videos | Two printers, two screens |
| [Rose-Youtu](https://ieeexplore.ieee.org/document/8279564) | 2018 | 20 | 500 / 2,850 videos | Print, screens, paper mask |
| [SiW](https://arxiv.org/abs/1803.11097) | 2018 | 165 | 1,320 / 3,300 videos | Print, phone, tablet, monitor |
| [CelebA-Spoof](https://link.springer.com/chapter/10.1007/978-3-030-58610-2_5) | 2020 | 10,177 | 156,384 / 469,153 images | Print, screens, paper mask |
| [WFAS](https://arxiv.org/abs/2304.05753) | 2023 | 469,920 | 529,571 / 853,729 images | 17 types, from posters to wax figures |

</div>

## Many attack types and masks

<div class="pb-grid-table pb-grid-table--dense" markdown>

| Dataset | Year | People | Live / spoof | Attacks |
|---|---|---|---|---|
| [3DMAD](https://ieeexplore.ieee.org/document/6810829) | 2013 | 17 | 170 / 85 videos | Paper and resin masks, with depth |
| [SiW-M](https://openaccess.thecvf.com/content_CVPR_2019/papers/Liu_Deep_Tree_Learning_for_Zero-Shot_Face_Anti-Spoofing_CVPR_2019_paper.pdf) | 2019 | 493 | 660 / 968 videos | 13 types: print, replay, masks, make-up, partial |
| [HiFiMask](https://arxiv.org/abs/2104.06148) | 2021 | 75 | 13,650 / 40,950 videos | Transparent, plaster and resin masks |
| [SiW-Mv2](https://github.com/CHELSEA234/Multi-domain-learning-FAS) | 2022 | 1,093 | 785 / 915 videos | 14 types |
| [SuHiFiMask](https://arxiv.org/abs/2301.00975) | 2022 | 101 | 10,195 / 10,195 videos | Prints, screens and masks, seen by surveillance cameras |

</div>

## Several cameras: colour, depth, infrared

<div class="pb-grid-table pb-grid-table--dense" markdown>

| Dataset | Year | People | Live / spoof | Sensors |
|---|---|---|---|---|
| [CASIA-SURF](https://openaccess.thecvf.com/content_CVPR_2019/papers/Zhang_A_Dataset_and_Benchmark_for_Large-Scale_Multi-Modal_Face_Anti-Spoofing_CVPR_2019_paper.pdf) | 2019 | 1,000 | 3,000 / 18,000 videos | Colour, depth, near-infrared |
| [WMCA](https://ieeexplore.ieee.org/document/8714076) | 2019 | 72 | 347 / 1,332 videos | Colour, depth, near-infrared, thermal |
| [HQ-WMCA](https://ieeexplore.ieee.org/abstract/document/9146362) | 2020 | 51 | 555 / 2,349 videos | The same, plus short-wave infrared |
| [CeFA](https://openaccess.thecvf.com/content/WACV2021/html/Liu_CASIA-SURF_CeFA_A_Benchmark_for_Multi-Modal_Cross-Ethnicity_Face_Anti-Spoofing_WACV_2021_paper.html) | 2020 | 1,607 | 6,300 / 27,900 videos | Colour, depth, near-infrared, three ethnic groups |

</div>

The figures follow the [survey list of Yu and others](https://github.com/ZitongYu/DeepFAS), except OULU-NPU, where the numbers follow the original paper.

## What public data does not give you

| Missing | Why it matters |
|---|---|
| Phones of today | Most recordings are years old. Cameras and screens have changed. |
| Injection | These sets show attacks in front of the camera only |
| Current face swaps | Tools change faster than datasets |
| Your customers and your capture app | A different crop or compression can move all scores |

## How to use them well

- **Test across datasets.** Train on some and test on one that was not used. The number you get is closer to real life than a test inside one dataset.
- **Read results with care.** Papers often report the half total error rate (HTER), the average of both errors. It hides the worst attack and cannot be compared with a lab letter.
- **Mix them.** Several sources give more variety than one large source.
- **Balance them.** Otherwise the largest dataset decides everything.
- **Record the source** of every image, so that you can remove one dataset later.

For deepfake detection there are other datasets, such as [FaceForensics++](https://github.com/ondyari/FaceForensics) and [Celeb-DF](https://github.com/yuezunli/celeb-deepfakeforensics). They have the same licence question.

<div class="pb-next" markdown>
[Data strategy](data.md)
[Metrics](../testing/metrics.md)
</div>
