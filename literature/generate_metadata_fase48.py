# -*- coding: utf-8 -*-
import csv

metadata_entries = [
    {
        "id": "kuppers2021bayesian",
        "judul": "Bayesian Confidence Calibration for Epistemic Uncertainty Modelling",
        "penulis": "Fabian Küppers, Jan Kronenberger, Jonas Schneider, Anselm Haselhoff",
        "tahun": "2021",
        "venue": "2021 IEEE Intelligent Vehicles Symposium (IV)",
        "doi": "10.1109/iv48863.2021.9575841",
        "url": "https://doi.org/10.1109/iv48863.2021.9575841",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "chen2022openpilot",
        "judul": "Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot",
        "penulis": "Li Chen, Penghao Wu, Kashyap Chitta, Bernhard Jaeger, Andreas Geiger, Hongyang Li",
        "tahun": "2022",
        "venue": "arXiv preprint",
        "doi": "10.48550/arXiv.2206.08176",
        "url": "https://arxiv.org/abs/2206.08176",
        "klaster": "E",
        "status": "DOWNLOADED",
        "tingkat_bukti": "preprint"
    },
    {
        "id": "kuros2022deep",
        "judul": "Traffic Sign Classification Using Deep and Quantum Neural Networks",
        "penulis": "Sylwia Kuros, Tomasz Kryjak",
        "tahun": "2022",
        "venue": "ICCVG 2022, Springer LNNS vol 598",
        "doi": "10.1007/978-3-031-22025-8_4",
        "url": "https://doi.org/10.1007/978-3-031-22025-8_4",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "lee2022faust",
        "judul": "Feature Alignment by Uncertainty and Self-Training for Source-Free Unsupervised Domain Adaptation",
        "penulis": "JoonHo Lee, Gyemin Lee",
        "tahun": "2023",
        "venue": "Neural Networks (Elsevier), Vol 161",
        "doi": "10.1016/j.neunet.2023.02.009",
        "url": "https://doi.org/10.1016/j.neunet.2023.02.009",
        "klaster": "C",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "cao2023ocsort",
        "judul": "Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking",
        "penulis": "Jinkun Cao, Xinshuo Weng, Rawal Khirodkar, Jiangmiao Pang, Kris Kitani",
        "tahun": "2023",
        "venue": "IEEE/CVF CVPR 2023",
        "doi": "10.1109/CVPR52729.2023.00934",
        "url": "https://doi.org/10.1109/CVPR52729.2023.00934",
        "klaster": "F",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "farzipour2023local",
        "judul": "Traffic Sign Recognition Using Local Vision Transformer",
        "penulis": "Ali Farzipour, Omid Nejati Manzari, Shahriar B. Shokouhi",
        "tahun": "2023",
        "venue": "2023 13th IEEE ICCKE",
        "doi": "10.1109/ICCKE60553.2023.10326288",
        "url": "https://doi.org/10.1109/ICCKE60553.2023.10326288",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "hu2023survey",
        "judul": "How Simulation Helps Autonomous Driving: A Survey of Sim2real, Digital Twins, and Parallel Intelligence",
        "penulis": "Xuemin Hu, Shen Li, Tingyu Huang, Bo Tang, Rouxing Huai, Long Chen",
        "tahun": "2024",
        "venue": "IEEE Transactions on Intelligent Vehicles, Vol 9(1)",
        "doi": "10.1109/TIV.2023.3312777",
        "url": "https://doi.org/10.1109/TIV.2023.3312777",
        "klaster": "E",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "devos2023effectiveness",
        "judul": "The Effectiveness of an Intelligent Speed Assistance System with Real-Time Speeding Interventions for Truck Drivers: A Belgian Simulator Study",
        "penulis": "Robrecht De Vos, Hélène De Pauw, Geert Van Eetvelde, Evert Vermeulen, Tom Brijs",
        "tahun": "2023",
        "venue": "Sustainability (MDPI), 15(6), 5226",
        "doi": "10.3390/su15065226",
        "url": "https://doi.org/10.3390/su15065226",
        "klaster": "D",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "alhindawi2024evaluation",
        "judul": "Evaluation and Optimization of Adaptive Cruise Control in Autonomous Vehicles using the CARLA Simulator: A Study on Performance under Wet and Dry Weather Conditions",
        "penulis": "Roza Al-Hindawi, Taqwa I. Alhadidi, Mohammad Adas",
        "tahun": "2024",
        "venue": "arXiv preprint",
        "doi": "10.48550/arXiv.2405.01504",
        "url": "https://arxiv.org/abs/2405.01504",
        "klaster": "G",
        "status": "DOWNLOADED",
        "tingkat_bukti": "preprint"
    },
    {
        "id": "alsiyeu2024enhancing",
        "judul": "Enhancing Traffic Sign Recognition with Tailored Data Augmentation: Addressing Class Imbalance and Instance Scarcity",
        "penulis": "Ulan Alsiyeu, Zhasdauren Duisebekov",
        "tahun": "2024",
        "venue": "arXiv preprint",
        "doi": "10.48550/arXiv.2406.03576",
        "url": "https://arxiv.org/abs/2406.03576",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "preprint"
    },
    {
        "id": "chen2024yolots",
        "judul": "YOLO-TS: Real-Time Traffic Sign Detection With Enhanced Accuracy Using Optimized Receptive Fields and Anchor-Free Fusion",
        "penulis": "Junzhou Chen, Heqiang Huang, Ronghui Zhang, Nengchao Lyu, Yanyong Guo, Hong-Ning Dai, Hong Yan",
        "tahun": "2025",
        "venue": "IEEE Transactions on Intelligent Transportation Systems",
        "doi": "10.1109/TITS.2025.3597710",
        "url": "https://doi.org/10.1109/TITS.2025.3597710",
        "klaster": "B",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "chen2024msgcyolo",
        "judul": "MSGC-YOLO: An Improved Lightweight Traffic Sign Detection Model under Snow Conditions",
        "penulis": "Junzhou Chen, Hao Fan",
        "tahun": "2024",
        "venue": "Mathematics (MDPI), 12(10), 1539",
        "doi": "10.3390/math12101539",
        "url": "https://doi.org/10.3390/math12101539",
        "klaster": "B",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "komisarenko2024improving",
        "judul": "Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness",
        "penulis": "Viacheslav Komisarenko, Meelis Kull",
        "tahun": "2024",
        "venue": "ECAI 2024, IOS Press FAIA Vol 392",
        "doi": "10.3233/FAIA240658",
        "url": "https://doi.org/10.3233/FAIA240658",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "liang2024tuning",
        "judul": "Tuning the Feedback Controller Gains is a Simple Way to Improve Autonomous Driving Performance",
        "penulis": "Wenyu Liang, Pablo R. Baldivieso, Ross Drummond, Donghwan Shin",
        "tahun": "2024",
        "venue": "2024 UKACC 14th International Conference on Control (CONTROL)",
        "doi": "10.1109/CONTROL60310.2024.10531819",
        "url": "https://doi.org/10.1109/CONTROL60310.2024.10531819",
        "klaster": "G",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "chaman2025deep",
        "judul": "Deep Learning-Based Speed Limit Sign Detection Integrated with PMSM FOC Drive for EV ADAS",
        "penulis": "A. Chaman, et al.",
        "tahun": "2025",
        "venue": "ETASR",
        "doi": "10.48084/etasr.10741",
        "url": "https://etasr.com/index.php/ETASR/article/view/10741",
        "klaster": "D",
        "status": "UNVERIFIED",
        "tingkat_bukti": "tidak terverifikasi"
    },
    {
        "id": "gao2025robust",
        "judul": "Robust and Safe Traffic Sign Recognition using N-version with Weighted Voting",
        "penulis": "Linyun Gao, Qiang Wen, Fumio Machida",
        "tahun": "2025",
        "venue": "arXiv preprint",
        "doi": "10.48550/arXiv.2507.06907",
        "url": "https://arxiv.org/abs/2507.06907",
        "klaster": "F",
        "status": "DOWNLOADED",
        "tingkat_bukti": "preprint"
    },
    {
        "id": "ibrahim2025enhancing",
        "judul": "Enhancing Traffic Sign Recognition On The Performance Based On Yolov8",
        "penulis": "Baba Ibrahim, Zhou Kui",
        "tahun": "2025",
        "venue": "Master's Thesis, Hubei Univ. of Automotive Tech",
        "doi": "TIDAK ADA DOI",
        "url": "https://huat.primo.exlibrisgroup.com.cn/",
        "klaster": "B",
        "status": "DOWNLOADED",
        "tingkat_bukti": "tesis-laporan"
    },
    {
        "id": "lee2025adaptive",
        "judul": "An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility Based on RLS with Multiple Constraints",
        "penulis": "Jeongwoo Lee, Kwangseok Oh",
        "tahun": "2025",
        "venue": "Electronics (MDPI), 14(20), 4111",
        "doi": "10.3390/electronics14204111",
        "url": "https://doi.org/10.3390/electronics14204111",
        "klaster": "G",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "marcomini2025using",
        "judul": "Using Images from a Video Game to Improve the Detection of Truck Axles",
        "penulis": "Leandro Arab Marcomini, Andre Luiz Cunha",
        "tahun": "2025",
        "venue": "arXiv preprint",
        "doi": "10.48550/arXiv.2509.25644",
        "url": "https://arxiv.org/abs/2509.25644",
        "klaster": "E",
        "status": "DOWNLOADED",
        "tingkat_bukti": "preprint"
    },
    {
        "id": "sielemann2025synset",
        "judul": "Synset Signset Germany: a Synthetic Dataset for German Traffic Sign Recognition",
        "penulis": "Anne Sielemann, Lena Loercher, Max-Lion Schumacher, Stefan Wolf, Masoud Roschani, Jens Ziehn, Juergen Beyerer",
        "tahun": "2024",
        "venue": "2024 IEEE 27th ITSC",
        "doi": "10.1109/ITSC58415.2024.10920175",
        "url": "https://doi.org/10.1109/ITSC58415.2024.10920175",
        "klaster": "C",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "vieira2025comparing",
        "judul": "Comparing Performance of Preprocessing Techniques for Traffic Sign Recognition Using a HOG-SVM",
        "penulis": "Luis Vieira",
        "tahun": "2025",
        "venue": "Research Project Report, Massey Univ.",
        "doi": "TIDAK ADA DOI",
        "url": "https://mro.massey.ac.nz/",
        "klaster": "C",
        "status": "DOWNLOADED",
        "tingkat_bukti": "tesis-laporan"
    },
    {
        "id": "lin2025yolollts",
        "judul": "YOLO-LLTS: Real-Time Low-Light Traffic Sign Detection via Prior-Guided Enhancement and Multibranch Feature Interaction",
        "penulis": "Ziyu Lin, Yunfan Wu, Yuhang Ma, Junzhou Chen, Ronghui Zhang, Jiaming Wu, Guodong Yin, Liang Lin",
        "tahun": "2025",
        "venue": "IEEE Transactions on Instrumentation and Measurement",
        "doi": "10.1109/TIM.2025.3604925",
        "url": "https://doi.org/10.1109/TIM.2025.3604925",
        "klaster": "B",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "lazar2026multimodal",
        "judul": "Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving",
        "penulis": "Meda Lazar, Sourab Sridhar, Shashwata Gupta, et al.",
        "tahun": "2026",
        "venue": "arXiv preprint",
        "doi": "10.48550/arXiv.2608.20874",
        "url": "https://arxiv.org/abs/2608.20874",
        "klaster": "F",
        "status": "DOWNLOADED",
        "tingkat_bukti": "preprint"
    },
    {
        "id": "urbinadominguez2026adastsr",
        "judul": "ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts for Andean Historic City Centers",
        "penulis": "Eduardo J. Urbina-Dominguez, et al.",
        "tahun": "2026",
        "venue": "Applied Sciences (MDPI), 16(6), 2664",
        "doi": "10.3390/app16062664",
        "url": "https://doi.org/10.3390/app16062664",
        "klaster": "D",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "weng2026multiresolution",
        "judul": "Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving",
        "penulis": "Qitao Weng, Heechul Yun",
        "tahun": "2026",
        "venue": "ACM/IEEE ICCPS 2026 (arXiv:2605.29138)",
        "doi": "10.48550/arXiv.2605.29138",
        "url": "https://arxiv.org/abs/2605.29138",
        "klaster": "G",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed"
    },
    {
        "id": "guo2017calibration",
        "judul": "On Calibration of Modern Neural Networks",
        "penulis": "Chuan Guo, Geoff Pleiss, Yu Sun, Kilian Q. Weinberger",
        "tahun": "2017",
        "venue": "ICML 2017 (PMLR 70:1321-1330)",
        "doi": "10.48550/arXiv.1706.04599",
        "url": "https://arxiv.org/abs/1706.04599",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed (dari luar filter tahun)"
    },
    {
        "id": "stallkamp2012man",
        "judul": "Man vs. computer: Benchmarking machine learning algorithms for traffic sign recognition",
        "penulis": "Johannes Stallkamp, Marc Schlipsing, Jan Salmen, Christian Igel",
        "tahun": "2012",
        "venue": "Neural Networks, Vol 32, pp. 323-332",
        "doi": "10.1016/j.neunet.2012.02.016",
        "url": "https://doi.org/10.1016/j.neunet.2012.02.016",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed (dari luar filter tahun)"
    },
    {
        "id": "he2016deep",
        "judul": "Deep Residual Learning for Image Recognition",
        "penulis": "Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun",
        "tahun": "2016",
        "venue": "IEEE CVPR 2016, pp. 770-778",
        "doi": "10.1109/CVPR.2016.90",
        "url": "https://doi.org/10.1109/CVPR.2016.90",
        "klaster": "A",
        "status": "DOWNLOADED",
        "tingkat_bukti": "peer-reviewed (dari luar filter tahun)"
    }
]

keys = ["id", "judul", "penulis", "tahun", "venue", "doi", "url", "klaster", "status", "tingkat_bukti"]

with open("literature/metadata.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=keys)
    writer.writeheader()
    writer.writerows(metadata_entries)

print(f"Generated updated metadata.csv with {len(metadata_entries)} entries.")
