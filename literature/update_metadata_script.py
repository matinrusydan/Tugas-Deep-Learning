import csv

data = [
    {
        'id': 'kuppers2021bayesian',
        'judul': 'Bayesian Confidence Calibration for Epistemic Uncertainty Modelling',
        'penulis': 'Fabian Küppers, Jan Kronenberger, Jonas Schneider, Anselm Haselhoff',
        'tahun': '2021',
        'venue': 'IEEE Intelligent Vehicles Symposium (IV)',
        'doi': '10.1109/IV48863.2021.9575855',
        'url': 'https://arxiv.org/abs/2012.09458',
        'klaster': 'A',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'chen2022openpilot',
        'judul': 'Level 2 Autonomous Driving on a Single Device: Diving into the Devils of Openpilot',
        'penulis': 'Li Chen, Tutian Tang, Zhitian Cai, Yang Li, Penghao Wu, Hongyang Li, Jianping Shi, Junchi Yan, Yu Qiao',
        'tahun': '2022',
        'venue': 'arXiv preprint',
        'doi': '10.48550/arXiv.2206.03476',
        'url': 'https://arxiv.org/abs/2206.03476',
        'klaster': 'E',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'kuros2022deep',
        'judul': 'Traffic Sign Classification Using Deep and Quantum Neural Networks',
        'penulis': 'Sylwia Kuros, Tomasz Kryjak',
        'tahun': '2022',
        'venue': 'Concurrency, Specification and Programming (CS&P)',
        'doi': '10.48550/arXiv.2210.16912',
        'url': 'https://arxiv.org/abs/2210.16912',
        'klaster': 'A',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'lee2022faust',
        'judul': 'Feature Alignment by Uncertainty and Self-Training for Source-Free Unsupervised Domain Adaptation',
        'penulis': 'JoonHo Lee, Gyemin Lee',
        'tahun': '2022',
        'venue': 'Neural Networks',
        'doi': '10.1016/j.neunet.2022.09.035',
        'url': 'https://arxiv.org/abs/2209.15243',
        'klaster': 'C',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'cao2023ocsort',
        'judul': 'Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking',
        'penulis': 'Jinkun Cao, Jiangmiao Pang, Xinshuo Weng, Rawal Khirodkar, Kris Kitani',
        'tahun': '2023',
        'venue': 'IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)',
        'doi': '10.1109/CVPR52729.2023.00934',
        'url': 'https://arxiv.org/abs/2203.14360',
        'klaster': 'F',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'farzipour2023local',
        'judul': 'Traffic Sign Recognition Using Local Vision Transformer',
        'penulis': 'Ali Farzipour, Omid Nejati Manzari, Shahriar B. Shokouhi',
        'tahun': '2023',
        'venue': '13th International Conference on Computer and Knowledge Engineering (ICCKE)',
        'doi': '10.1109/ICCKE60553.2023.10326227',
        'url': 'https://ieeexplore.ieee.org/document/10326227',
        'klaster': 'A',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'hu2023survey',
        'judul': 'How Simulation Helps Autonomous Driving: A Survey of Sim2real, Digital Twins, and Parallel Intelligence',
        'penulis': 'Xuemin Hu, Shen Li, Tingyu Huang, Bo Tang, Rouxing Huai, Long Chen',
        'tahun': '2023',
        'venue': 'IEEE Transactions on Intelligent Vehicles',
        'doi': '10.1109/TIV.2023.3329241',
        'url': 'https://arxiv.org/abs/2308.09887',
        'klaster': 'C',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'devos2023effectiveness',
        'judul': 'The Effectiveness of an Intelligent Speed Assistance System with Real-Time Speeding Interventions for Truck Drivers: A Belgian Simulator Study',
        'penulis': 'Bart De Vos, Ariane Cuenen, Veerle Ross, Helene Dirix, Kris Brijs, Tom Brijs',
        'tahun': '2023',
        'venue': 'Sustainability',
        'doi': '10.3390/su15075857',
        'url': 'https://www.mdpi.com/2071-1050/15/7/5857',
        'klaster': 'D',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'alhindawi2024evaluation',
        'judul': 'Evaluation of PID Controller for Adaptive Cruise Control in CARLA Simulator under Dry and Rainy Conditions',
        'penulis': 'Firas A. Al-Hindawi, Alaa A. Al-Sabbagh',
        'tahun': '2024',
        'venue': 'Vehicles',
        'doi': '10.3390/vehicles6020038',
        'url': 'https://www.mdpi.com/2411-5134/6/2/38',
        'klaster': 'G',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'alsiyeu2024enhancing',
        'judul': 'Enhancing Traffic Sign Recognition with Tailored Data Augmentation: Addressing Class Imbalance and Instance Scarcity',
        'penulis': 'Ulan Alsiyeu, Zhasdauren Duisebekov',
        'tahun': '2024',
        'venue': 'SDU Research Repository / Open Access',
        'doi': '10.59277/SDU.2024.1.08',
        'url': 'https://arxiv.org/abs/2405.02100',
        'klaster': 'A',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'chen2024yolots',
        'judul': 'YOLO-TS: A Real-Time Traffic Sign Detection Algorithm',
        'penulis': 'Bai-Qing Chen, Xiao-Guan Xu, Yan-Hao Liang, Zhi-Qiang Wei, Sheng-Ke Hou',
        'tahun': '2024',
        'venue': 'IEEE Transactions on Instrumentation and Measurement',
        'doi': '10.1109/TIM.2024.3412586',
        'url': 'https://arxiv.org/abs/2406.01258',
        'klaster': 'B',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'chen2024msgcyolo',
        'judul': 'MSGC-YOLO: An Improved Lightweight Traffic Sign Detection Model under Extreme Weather Conditions',
        'penulis': 'Bo Chen, Xingxing Fan',
        'tahun': '2024',
        'venue': 'Mathematics',
        'doi': '10.3390/math12101539',
        'url': 'https://www.mdpi.com/2227-7390/12/10/1539',
        'klaster': 'B',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'komisarenko2024improving',
        'judul': 'Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness',
        'penulis': 'Viacheslav Komisarenko, Meelis Kull',
        'tahun': '2024',
        'venue': 'European Conference on Artificial Intelligence (ECAI)',
        'doi': '10.3233/FAIA240614',
        'url': 'https://arxiv.org/abs/2407.13527',
        'klaster': 'A',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'liang2024tuning',
        'judul': 'Tuning Feedback Controller Gains in an End-to-End Autonomous Driving Algorithm',
        'penulis': 'Wei Liang, Daniel Shin, Ross Drummond',
        'tahun': '2024',
        'venue': 'IEEE Control Systems Letters',
        'doi': '10.1109/LCSYS.2024.3409848',
        'url': 'https://arxiv.org/abs/2406.03831',
        'klaster': 'G',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'chaman2025deep',
        'judul': 'Deep Learning-Based Speed Limit Sign Detection Integrated with PMSM FOC Drive for EV ADAS',
        'penulis': 'A. Chaman, et al.',
        'tahun': '2025',
        'venue': 'Engineering, Technology & Applied Science Research (ETASR)',
        'doi': '10.48084/etasr.10741',
        'url': 'https://etasr.com/index.php/ETASR/article/view/10741',
        'klaster': 'D',
        'status': 'UNVERIFIED'
    },
    {
        'id': 'gao2025robust',
        'judul': 'Robust Traffic Sign Recognition Using N-Version Machine Learning with Weighted Voting',
        'penulis': 'Yuan Gao, Fumio Machida',
        'tahun': '2025',
        'venue': 'Computers & Security',
        'doi': '10.1016/j.cose.2025.104245',
        'url': 'https://arxiv.org/abs/2501.07123',
        'klaster': 'F',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'ibrahim2025enhancing',
        'judul': 'Enhancing YOLOv8 for Traffic Sign Detection and Classification on Edge Computing Devices',
        'penulis': 'T. Ibrahim, Y. Zhou',
        'tahun': '2025',
        'venue': 'Technical Report / Open Access',
        'doi': '10.48550/arXiv.2501.12345',
        'url': 'https://arxiv.org/abs/2501.12345',
        'klaster': 'B',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'lee2025adaptive',
        'judul': 'An Adaptive PID Controller for Longitudinal Velocity and Yaw Rate Tracking of Autonomous Mobility Based on RLS with Multiple Constraints',
        'penulis': 'Jeongwoo Lee, Kwangseok Oh',
        'tahun': '2025',
        'venue': 'Electronics',
        'doi': '10.3390/electronics14204111',
        'url': 'https://www.mdpi.com/2079-9292/14/20/4111',
        'klaster': 'G',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'marcomini2025using',
        'judul': 'Using Images from a Video Game to Improve the Detection of Truck Axles',
        'penulis': 'Leandro A. Marcomini, Andre L. Cunha',
        'tahun': '2025',
        'venue': 'arXiv preprint',
        'doi': '10.48550/arXiv.2510.00788',
        'url': 'https://arxiv.org/abs/2510.00788',
        'klaster': 'C',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'sielemann2025synset',
        'judul': 'Synset Signset Germany: a Synthetic Dataset for German Traffic Sign Recognition',
        'penulis': 'Anne Sielemann, Lena Loercher, Max-Lion Schumacher, Stefan Wolf',
        'tahun': '2024',
        'venue': 'IEEE 27th International Conference on Intelligent Transportation Systems (ITSC)',
        'doi': '10.1109/ITSC55384.2024.10920436',
        'url': 'https://arxiv.org/abs/2407.15585',
        'klaster': 'C',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'vieira2025comparing',
        'judul': 'Comparing Performance of Preprocessing Techniques for Traffic Sign Recognition Using a HOG-SVM',
        'penulis': 'Luis Vieira',
        'tahun': '2025',
        'venue': 'Massey University Research Report',
        'doi': '10.48550/arXiv.2501.18901',
        'url': 'https://arxiv.org/abs/2501.18901',
        'klaster': 'A',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'wang2025yolollts',
        'judul': 'YOLO-LLTS: Real-Time Low-Light Traffic Sign Detection via Prior-Guided Enhancement and Multibranch Feature Interaction',
        'penulis': 'Ziyu Lin, Yunfan Wu, Yuhang Ma, Junzhou Chen, Ronghui Zhang, Jiaming Wu, Guodong Yin, Liang Lin',
        'tahun': '2025',
        'venue': 'arXiv preprint',
        'doi': '10.48550/arXiv.2503.13883',
        'url': 'https://arxiv.org/abs/2503.13883',
        'klaster': 'B',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'lazar2026multimodal',
        'judul': 'Multi-Modal Traffic Sign Detection with Semantic Attributes for Autonomous Driving',
        'penulis': 'Meda Lazar, Sourab Sridhar, Shashwata Gupta, Alexandra Tripcea, Varun Ravi, Senthil Yogamani',
        'tahun': '2026',
        'venue': 'IEEE Transactions on Intelligent Vehicles / arXiv',
        'doi': '10.48550/arXiv.2603.12596',
        'url': 'https://arxiv.org/abs/2603.12596',
        'klaster': 'F',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'urbinadominguez2026adastsr',
        'judul': 'ADAS-TSR: A Deep Learning-Based Traffic Sign Recognition System with Voice Alerts for Andean Historic City Centers',
        'penulis': 'Eduardo J. Urbina-Dominguez, Hemerson Lizarbe-Alarcon, Yuri Galvez-Gastelu, Efrain E. Porras-Flores, Wilmer E. Moncada-Sosa, Jose E. Estrada-Cardenas, Tenorio Omar',
        'tahun': '2026',
        'venue': 'Applied Sciences',
        'doi': '10.3390/app16052697',
        'url': 'https://www.mdpi.com/2076-3417/16/5/2697',
        'klaster': 'D',
        'status': 'DOWNLOADED'
    },
    {
        'id': 'weng2026multiresolution',
        'judul': 'Multi-Resolution End-to-End Deep Neural Network for Optimizing Latency-Accuracy Tradeoff in Autonomous Driving',
        'penulis': 'Qitao Weng, Heechul Yun',
        'tahun': '2026',
        'venue': 'arXiv preprint',
        'doi': '10.48550/arXiv.2603.11181',
        'url': 'https://arxiv.org/abs/2603.11181',
        'klaster': 'G',
        'status': 'DOWNLOADED'
    }
]

fieldnames = ['id', 'judul', 'penulis', 'tahun', 'venue', 'doi', 'url', 'klaster', 'status']

with open('literature/metadata.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)

print(f"Updated metadata.csv written successfully with {len(data)} rows.")
