# Results and settings

All tables of the paper, followed by the settings and additional results that are not in the paper.

## Tables of the paper

**Table 1.** PANDA six-level ISUP grading with three, five and eight simulated pathologists, against the true grade (mean over the settings with altered pathologists, excluding the limit cases in which a majority shares the bias: 48, 12 and 9). BA: balanced accuracy; QWK: quadratic weighted kappa; ±1: share of slides within one grade of the truth. †Upper reference, not available in practice. Best among methods trained on written labels in bold

| Method | Three pathologists: BA | Three pathologists: Macro-F1 | Three pathologists: QWK | Three pathologists: ±1 | Five pathologists: BA | Five pathologists: Macro-F1 | Five pathologists: QWK | Five pathologists: ±1 | Eight pathologists: BA | Eight pathologists: Macro-F1 | Eight pathologists: QWK | Eight pathologists: ±1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trained on the true grade† | 0.704 | 0.703 | 0.908 | 0.949 | 0.708 | 0.708 | 0.913 | 0.953 | 0.709 | 0.708 | 0.913 | 0.949 |
| Own data | 0.598 | 0.596 | 0.868 | 0.919 | 0.581 | 0.581 | 0.862 | 0.913 | 0.568 | 0.569 | 0.856 | 0.906 |
| Pooling | 0.646 | 0.644 | 0.888 | 0.933 | 0.674 | 0.672 | 0.904 | 0.945 | 0.682 | 0.682 | 0.902 | 0.942 |
| Joint confusion matrix | 0.660 | 0.658 | 0.894 | 0.939 | 0.691 | 0.689 | **0.907** | 0.946 | 0.689 | 0.688 | **0.906** | **0.946** |
| TraceReg | 0.662 | 0.660 | **0.895** | 0.938 | 0.692 | **0.691** | **0.907** | 0.947 | 0.687 | 0.686 | 0.905 | 0.945 |
| MBEM | 0.652 | 0.648 | 0.892 | 0.935 | 0.678 | 0.671 | 0.903 | 0.943 | 0.684 | 0.680 | 0.903 | 0.941 |
| CoNAL | 0.651 | 0.649 | 0.889 | 0.933 | 0.681 | 0.678 | 0.902 | 0.942 | 0.683 | 0.683 | 0.898 | 0.939 |
| UnionNet | 0.650 | 0.646 | 0.888 | 0.931 | 0.679 | 0.675 | 0.903 | 0.942 | 0.682 | 0.680 | 0.902 | 0.942 |
| GeoCrowdNet (W) | 0.654 | 0.652 | 0.890 | 0.934 | 0.681 | 0.678 | 0.904 | 0.943 | 0.682 | 0.680 | 0.901 | 0.942 |
| CrowdAR | 0.654 | 0.650 | 0.889 | 0.931 | 0.681 | 0.677 | 0.904 | 0.941 | 0.681 | 0.678 | 0.902 | 0.942 |
| Filter-and-retrain | 0.645 | 0.645 | 0.889 | 0.935 | 0.672 | 0.672 | 0.903 | 0.946 | 0.680 | 0.681 | **0.906** | 0.945 |
| StyleBridge (ours) | **0.666** | **0.664** | **0.895** | **0.941** | **0.693** | **0.691** | **0.907** | **0.948** | **0.694** | **0.694** | 0.905 | 0.944 |
| StyleBridge > pooling (BA) | 40/48 settings |  |  |  | 12/12 |  |  |  | 9/9 |  |  |  |

**Table 2.** CrowdGleason, four Gleason classes, seven real pathologists, one label per training patch: results against the expert reference on the 2,926 test patches (mean ± SD over three runs). Own data: mean of the seven classifiers trained on one pathologist's labels each. Bal. acc.: balanced accuracy; κ: Cohen's kappa; QWK: quadratic weighted kappa. *: StyleBridge significantly better than this method (paired bootstrap over the 232 test slides, 95% CI excluding 0). †Upper reference that uses all labels of all pathologists, not available when each patch has one label. Best among the methods trained on single labels in bold

| Method | Accuracy | Bal. acc. | Macro-F1 | κ | QWK |
|---|---|---|---|---|---|
| All labels, Dawid–Skene aggregate† | 0.901 ± 0.001 | 0.793 ± 0.002 | 0.738 ± 0.002 | 0.762 ± 0.002 | 0.800 ± 0.004 |
| Own data | 0.718* ± 0.001 | 0.571* ± 0.002 | 0.504* ± 0.003 | 0.492* ± 0.003 | 0.521* ± 0.001 |
| Pooling | 0.754* ± 0.004 | 0.702* ± 0.010 | 0.575* ± 0.003 | 0.519* ± 0.003 | 0.494* ± 0.003 |
| Joint confusion matrix | 0.872 ± 0.001 | 0.753* ± 0.003 | 0.669* ± 0.004 | 0.702* ± 0.003 | 0.719 ± 0.004 |
| TraceReg | 0.871* ± 0.002 | 0.755* ± 0.007 | 0.668* ± 0.002 | 0.701* ± 0.005 | 0.718 ± 0.005 |
| MBEM | 0.821* ± 0.008 | 0.738* ± 0.003 | 0.615* ± 0.006 | 0.623* ± 0.011 | 0.604* ± 0.023 |
| CoNAL | 0.783* ± 0.004 | 0.730* ± 0.006 | 0.603* ± 0.005 | 0.566* ± 0.005 | 0.540* ± 0.006 |
| UnionNet | 0.738* ± 0.007 | 0.699* ± 0.003 | 0.562* ± 0.003 | 0.504* ± 0.009 | 0.475* ± 0.006 |
| GeoCrowdNet (F) | 0.789* ± 0.002 | 0.729* ± 0.008 | 0.595* ± 0.004 | 0.577* ± 0.004 | 0.559* ± 0.005 |
| GeoCrowdNet (W) | 0.794* ± 0.003 | 0.731* ± 0.004 | 0.599* ± 0.006 | 0.582* ± 0.004 | 0.568* ± 0.004 |
| MaDL | 0.693* ± 0.211 | 0.719* ± 0.081 | 0.563* ± 0.116 | 0.508* ± 0.221 | 0.490* ± 0.249 |
| CrowdAR | 0.793* ± 0.002 | 0.735* ± 0.008 | 0.605* ± 0.006 | 0.583* ± 0.004 | 0.557* ± 0.008 |
| Annot-Mix | 0.830* ± 0.003 | 0.726* ± 0.008 | 0.612* ± 0.001 | 0.633* ± 0.005 | 0.653* ± 0.009 |
| COINNet | 0.796* ± 0.003 | 0.717* ± 0.009 | 0.595* ± 0.006 | 0.585* ± 0.004 | 0.576* ± 0.011 |
| Filter-and-retrain | 0.811* ± 0.005 | 0.737* ± 0.011 | 0.639* ± 0.007 | 0.605* ± 0.007 | 0.591* ± 0.019 |
| StyleBridge (ours) | **0.883** ± 0.001 | **0.793** ± 0.006 | **0.694** ± 0.004 | **0.736** ± 0.002 | **0.724** ± 0.009 |

**Table 3.** Three-class grading of gastric biopsies with attention MIL (mean ± SD over three runs). Upper part: GastroGroup-1K on the standard of the first pathologist (slides of P1 and P2, n=332; five-fold cross-validation, every slide tested once). Lower part: external validation on REG2026, 1,585 gastric endoscopic biopsy slides from four institutions (341 non-neoplastic, 480 adenoma, 764 adenocarcinoma; reference: diagnosis of the report); the models were trained once on all G1/G3/G5 slides of GastroGroup-1K and applied without retraining (the paper), and Own data is the mean of the three models trained on one pathologist's slides each. Bal. acc.: balanced accuracy; AUROC/AUPRC: macro one-vs-rest; QWK: quadratic weighted kappa; Rec.: recall of non-neoplastic mucosa (NN), adenoma (A) and carcinoma (C). *: StyleBridge significantly better than this method (paired bootstrap over cases in the upper part and over slides in the lower part, 95% CI excluding 0). Best in each part in bold

| Data | Method | Accuracy | Bal. acc. | Macro-F1 | AUROC | AUPRC | QWK | Rec. NN | Rec. A | Rec. C |
|---|---|---|---|---|---|---|---|---|---|---|
| GastroGroup-1K (cross-validation) | Own data | 0.934 ± 0.004 | 0.918 ± 0.003 | 0.904 ± 0.006 | 0.987 ± 0.001 | **0.966** ± 0.001 | 0.899 ± 0.006 | 0.838 ± 0.018 | 0.949 ± 0.010 | 0.968 ± 0.002 |
|  | Pooling | 0.935* ± 0.003 | 0.908* ± 0.005 | 0.912* ± 0.004 | 0.985 ± 0.002 | 0.955 ± 0.002 | 0.876* ± 0.006 | 0.833 ± 0.006 | 0.913* ± 0.018 | 0.979 ± 0.002 |
|  | Joint confusion matrix | 0.939* ± 0.004 | 0.909* ± 0.006 | 0.918 ± 0.005 | 0.988 ± 0.000 | 0.959 ± 0.001 | 0.881 ± 0.011 | 0.833 ± 0.012 | 0.906* ± 0.010 | 0.987 ± 0.002 |
|  | TraceReg | 0.940 ± 0.004 | 0.910* ± 0.005 | 0.919 ± 0.005 | 0.988 ± 0.001 | 0.960 ± 0.002 | 0.882 ± 0.010 | 0.838 ± 0.010 | 0.906* ± 0.010 | 0.987 ± 0.006 |
|  | MBEM | 0.940 ± 0.002 | 0.917 ± 0.002 | 0.918 ± 0.002 | 0.984 ± 0.002 | 0.956 ± 0.002 | 0.886 ± 0.007 | 0.842 ± 0.016 | 0.928 ± 0.010 | 0.981 ± 0.004 |
|  | CoNAL | 0.943 ± 0.002 | 0.912 ± 0.005 | 0.917 ± 0.003 | 0.985* ± 0.001 | 0.949* ± 0.001 | 0.904 ± 0.007 | **0.867** ± 0.006 | 0.884* ± 0.010 | 0.985 ± 0.000 |
|  | UnionNet | 0.938 ± 0.001 | 0.904* ± 0.006 | 0.909* ± 0.003 | 0.984* ± 0.001 | 0.949* ± 0.002 | 0.897 ± 0.004 | 0.858 ± 0.006 | 0.870* ± 0.018 | 0.984 ± 0.005 |
|  | GeoCrowdNet (W) | 0.938 ± 0.001 | 0.903* ± 0.005 | 0.909* ± 0.001 | 0.984* ± 0.001 | 0.947* ± 0.002 | 0.896 ± 0.007 | 0.854 ± 0.006 | 0.870* ± 0.018 | 0.985 ± 0.004 |
|  | CrowdAR | 0.941 ± 0.001 | 0.910 ± 0.005 | 0.914 ± 0.002 | 0.985* ± 0.001 | 0.949* ± 0.003 | 0.903 ± 0.004 | 0.863 ± 0.010 | 0.884* ± 0.010 | 0.984 ± 0.005 |
|  | Filter-and-retrain | 0.935 ± 0.003 | 0.894* ± 0.005 | 0.903 ± 0.003 | 0.985* ± 0.001 | 0.956 ± 0.002 | 0.898 ± 0.008 | 0.846 ± 0.006 | 0.848* ± 0.018 | **0.989** ± 0.002 |
|  | StyleBridge (ours) | **0.949** ± 0.002 | **0.932** ± 0.006 | **0.928** ± 0.006 | **0.990** ± 0.000 | **0.966** ± 0.001 | **0.907** ± 0.001 | 0.854 ± 0.012 | **0.957** ± 0.018 | 0.984 ± 0.002 |
| REG2026 (external) | Own data | 0.827* ± 0.002 | 0.809* ± 0.004 | 0.811* ± 0.003 | 0.940* ± 0.000 | 0.877* ± 0.001 | 0.750* ± 0.005 | 0.774 ± 0.016 | 0.754* ± 0.017 | 0.897* ± 0.004 |
|  | Pooling | 0.830* ± 0.007 | 0.804* ± 0.012 | 0.814* ± 0.010 | 0.946* ± 0.004 | 0.888* ± 0.007 | 0.761* ± 0.010 | 0.726* ± 0.033 | 0.769* ± 0.024 | 0.915 ± 0.009 |
|  | Joint confusion matrix | 0.861 ± 0.004 | 0.842 ± 0.007 | 0.848 ± 0.004 | 0.961 ± 0.001 | 0.915 ± 0.001 | 0.805 ± 0.003 | 0.793 ± 0.003 | 0.810* ± 0.027 | 0.923 ± 0.011 |
|  | TraceReg | 0.860 ± 0.002 | 0.840 ± 0.004 | 0.846 ± 0.002 | 0.960 ± 0.001 | 0.913 ± 0.001 | 0.802 ± 0.003 | 0.785 ± 0.003 | 0.813* ± 0.018 | 0.923 ± 0.008 |
|  | MBEM | 0.834* ± 0.006 | 0.808* ± 0.012 | 0.818* ± 0.010 | 0.945* ± 0.004 | 0.890* ± 0.006 | 0.766* ± 0.009 | 0.726* ± 0.037 | 0.785* ± 0.021 | 0.912 ± 0.011 |
|  | CoNAL | 0.855 ± 0.011 | 0.831* ± 0.015 | 0.841 ± 0.013 | 0.960 ± 0.002 | 0.913 ± 0.003 | 0.811 ± 0.009 | 0.780 ± 0.028 | 0.776* ± 0.021 | 0.938 ± 0.005 |
|  | UnionNet | 0.862 ± 0.016 | 0.842 ± 0.021 | **0.851** ± 0.018 | **0.963** ± 0.003 | **0.920** ± 0.004 | **0.817** ± 0.015 | 0.817 ± 0.027 | 0.766* ± 0.041 | **0.942** ± 0.004 |
|  | GeoCrowdNet (W) | 0.859 ± 0.013 | 0.838 ± 0.018 | 0.848 ± 0.015 | 0.962 ± 0.002 | 0.918 ± 0.002 | 0.814 ± 0.012 | 0.814 ± 0.031 | 0.758* ± 0.027 | **0.942** ± 0.005 |
|  | CrowdAR | 0.860 ± 0.012 | 0.840 ± 0.018 | 0.848 ± 0.014 | 0.961 ± 0.003 | 0.918 ± 0.006 | 0.814 ± 0.010 | 0.814 ± 0.038 | 0.768* ± 0.026 | 0.937 ± 0.008 |
|  | Filter-and-retrain | 0.841* ± 0.006 | 0.830 ± 0.003 | 0.833 ± 0.006 | 0.947* ± 0.003 | 0.895* ± 0.004 | 0.796 ± 0.011 | **0.895** ± 0.022 | 0.669* ± 0.021 | 0.925 ± 0.010 |
|  | StyleBridge (ours) | **0.863** ± 0.005 | **0.844** ± 0.009 | 0.848 ± 0.007 | 0.961 ± 0.002 | 0.914 ± 0.003 | 0.807 ± 0.006 | 0.769 ± 0.030 | **0.847** ± 0.008 | 0.915 ± 0.008 |

**Table 4.** Ablation (mean ± SD over three runs). Upper part: the components of StyleBridge added one at a time to pooling. Second row: style tables estimated from a pooled model, which saw each pathologist's labels. Third row: tables estimated from the readers of the other pathologists, with uniform weights. Lower part: one design choice of StyleBridge changed. Fifth row: a single style table, fitted on the slides of all pathologists, replaces the table of each pathologist. Sixth row: the style tables are initialised at those of StyleBridge and then trained together with the classifier instead of being kept fixed. GastroGroup-1K: attention MIL, five-fold cross-validation, on the standard of the first pathologist (slides of P1 and P2); P1–P3: balanced accuracy averaged over the three sets, each against its own labels; P3: balanced accuracy on the slides of P3. CrowdGleason: against the expert reference. *: StyleBridge significantly better than this row (paired bootstrap)

| Configuration | GastroGroup-1K (three annotation sets): Accuracy | GastroGroup-1K (three annotation sets): Bal. acc. | GastroGroup-1K (three annotation sets): Macro-F1 | GastroGroup-1K (three annotation sets): QWK | GastroGroup-1K (three annotation sets): P1–P3 | GastroGroup-1K (three annotation sets): P3 | CrowdGleason (seven pathologists): Accuracy | CrowdGleason (seven pathologists): Bal. acc. | CrowdGleason (seven pathologists): Macro-F1 | CrowdGleason (seven pathologists): QWK |
|---|---|---|---|---|---|---|---|---|---|---|
| Pooling (no style tables) | 0.935* ± 0.003 | 0.908* ± 0.005 | 0.912* ± 0.004 | 0.876* ± 0.006 | 0.844* ± 0.006 | 0.705 ± 0.009 | 0.754* ± 0.004 | 0.702* ± 0.010 | 0.575* ± 0.003 | 0.494* ± 0.003 |
| + Style tables from a pooled model | 0.941 ± 0.005 | 0.913* ± 0.007 | 0.919 ± 0.005 | 0.886 ± 0.012 | 0.849* ± 0.005 | 0.708 ± 0.006 | 0.576* ± 0.031 | 0.668* ± 0.012 | 0.505* ± 0.013 | 0.275* ± 0.032 |
| + Tables from the other pathologists' readers | 0.950 ± 0.001 | 0.934 ± 0.001 | 0.930 ± 0.003 | 0.908 ± 0.003 | 0.872 ± 0.004 | 0.741 ± 0.010 | 0.748* ± 0.010 | 0.721* ± 0.002 | 0.563* ± 0.004 | 0.466* ± 0.013 |
| + Compatibility weights (StyleBridge) | 0.949 ± 0.002 | 0.932 ± 0.006 | 0.928 ± 0.006 | 0.907 ± 0.001 | 0.868 ± 0.004 | 0.732 ± 0.002 | 0.883 ± 0.001 | 0.793 ± 0.006 | 0.694 ± 0.004 | 0.724 ± 0.009 |
| One table for all pathologists | 0.950 ± 0.001 | 0.931 ± 0.001 | 0.930 ± 0.001 | 0.908 ± 0.004 | 0.857 ± 0.004 | 0.697* ± 0.012 | 0.780* ± 0.008 | 0.729* ± 0.007 | 0.608* ± 0.005 | 0.502* ± 0.006 |
| Tables trained with the classifier | 0.941 ± 0.005 | 0.913* ± 0.007 | 0.920 ± 0.006 | 0.886 ± 0.012 | 0.846* ± 0.009 | 0.699 ± 0.011 | 0.881 ± 0.003 | 0.753* ± 0.005 | 0.681 ± 0.004 | 0.715 ± 0.012 |

## Gastric dataset: slides per annotation set

The 1,036 slides come from 901 cases (patients); all slides of a case are in the same fold. Table 5 gives the number of slides per annotation set and Group (P1, P2: the two periods of the first pathologist; P3: second pathologist).

**Table 5.** Slides per annotation set and Group

| Set | Cases | G1 | G2 | G3 | G4 | G5 | Total |
|---|---|---|---|---|---|---|---|
| P1 | 207 | 32 | 81 | 29 | 62 | 58 | 262 |
| P2 | 255 | 48 | 44 | 17 | 29 | 148 | 286 |
| P3 | 452 | 111 | 134 | 49 | 6 | 188 | 488 |
| All | 901 | 191 | 259 | 95 | 97 | 394 | 1,036 |

Thirteen cases contain slides of two sets; each slide has one label.

## Implementation details

**Table 6.** Settings used in all gastric experiments

| Item | Setting |
|---|---|
| Features | UNI2-h, 1,536-d, one embedding per 128 μm tissue field; standardised with the mean and SD of the training folds |
| Preprocessing | Per scan batch, the mean of fields the model classifies as normal mucosa (p>0.9, model trained on the training folds) is shifted to that of the training folds; fitted without test labels |
| Outputs | The classifier and the style tables have one entry for each of the five Groups; Groups 2 and 4 never occur as training labels, and predictions use the three definite outputs, renormalised |
| Attention MIL | Linear(1536,64)–ReLU–Dropout(0.5); gated attention (64 units); linear classifier |
| Transformer MIL | Linear(1536,64)–ReLU–Dropout(0.5); class token; 2 encoder layers (4 heads, feed-forward 128, dropout 0.1); at most 512 fields sampled per slide during training |
| Optimisation | AdamW, learning rate 2×10<sup>−4</sup>, weight decay 10<sup>−2</sup>, cosine schedule, 12 epochs, one slide per step, class-balanced sampling |
| Ensembles | Three networks per model; each experiment repeated with three seed offsets; results are means over the three repeats |
| Readers | One per pathologist: an ensemble of three networks (two on PANDA) trained on all of the pathologist's slides, which reads the slides of the other pathologists |
| Style tables | EM on P(y given x) = sum_z q_z(x) T[z, y]. E-step: r_i(z) ∝ q_z(x_i) T[z, y_i], normalised over z. M-step: T[z,y]=(N_zy+α) / sum_y' (N_zy' + α) with the expected counts N_zy = sum of r_i(z) over the images with y_i = y and α=0.5. 300 iterations, initialised at 0.6I+0.08 with rows normalised |
| Weights | w_e=exp(−(s_e − min_f s_f) / sd(s)), s_e the mean symmetric conditional entropy of pathologist e with all others; all weights are 1 when sd(s)=0 |
| Joint confusion matrix | Shared classifier and one 5×5 matrix per pathologist (row-softmax of logits initialised at 3I, learning rate 3×10<sup>−2</sup>), trained jointly; balanced over pathologist and label |
| TraceReg | As the joint confusion matrix, with the matrices of Tanno et al. (row-normalised softplus, initialised at 6I-5) and their penalty, λ times the mean trace of the matrices; λ=0.01, the value of the original experiments. With 0.001 and 0.1 balanced accuracy is lower on PANDA and CrowdGleason and differs by at most 0.004 on the gastric data |
| MBEM | The pooled model predicts a class for every training image; one confusion matrix per pathologist and the class prior are counted from these predictions; a new model is trained on the resulting posterior of each label; two rounds |
| Recent methods | CoNAL (common and individual matrices, λ=10<sup>−5</sup>, embedding 20), UnionNet (ε=10<sup>−5</sup>), GeoCrowdNet (matrices initialised at the identity, λ=10<sup>−3</sup>; F: volume of the classifier outputs of a batch, W: volume of the matrices), MaDL (η=0.8, embedding 16), CrowdAR (λ=0.9, embedding 128), Annot-Mix (α=1, η=0.9, embedding 128) and COINNet (λ_1=λ_2=10<sup>−2</sup>). Loss, parameterisation, initialisation and default values follow the public implementations, with one learning rate for all parameters as there. Classifier, optimiser, schedule and sampling are ours; predictions use the classifier alone |
| Recent methods, other settings | With slides drawn balanced over pathologist and label, as for the joint confusion matrix, the four methods trained on slides reach balanced accuracies of 0.857–0.869 on REG2026, and pooling reaches 0.832 (0.804 with the class-balanced sampling). With a learning rate of 3×10<sup>−2</sup> for the matrices, as for the joint confusion matrix, the highest balanced accuracy of the eight methods on CrowdGleason is 0.739 (CoNAL) and the highest accuracy 0.861 (CrowdAR), and GeoCrowdNet and COINNet vary strongly between runs |
| Filter-and-retrain | 3-fold out-of-fold predictions; a slide is removed if the prediction differs from its label and the label has probability <0.25 |
| Confidence intervals | Paired bootstrap over cases (500 resamples), 2.5th and 97.5th percentiles |

## Additional results on the gastric data

**Table 7.** Pooling vs. StyleBridge on the slides of each annotation set against its own labels (attention MIL)

| Slides | Method | Bal. acc. | Macro-F1 | AUROC | QWK |
|---|---|---|---|---|---|
| P1 (n=119) | Pooling | 0.907 | 0.910 | 0.979 | 0.899 |
|  | StyleBridge | **0.939** | **0.941** | **0.990** | **0.942** |
| P2 (n=213) | Pooling | 0.919 | 0.915 | 0.989 | 0.858 |
|  | StyleBridge | **0.933** | **0.917** | **0.990** | **0.884** |
| P3 (n=348) | Pooling | 0.705 | **0.692** | **0.884** | **0.731** |
|  | StyleBridge | **0.732** | 0.664 | 0.873 | 0.671 |

Table 8 gives the comparison on the standard of the first pathologist with transformer MIL.

**Table 8.** Three-class grading on the standard of the first pathologist with transformer MIL (slides of P1 and P2, n=332; five-fold cross-validation, every slide tested once; mean ± SD over three runs). Metrics, * and bold as in the upper part of Table 3

| Method | Accuracy | Bal. acc. | Macro-F1 | AUROC | AUPRC | QWK | Rec. NN | Rec. A | Rec. C |
|---|---|---|---|---|---|---|---|---|---|
| Own data | 0.901* ± 0.002 | 0.870* ± 0.005 | 0.864* ± 0.003 | 0.970 ± 0.002 | 0.909* ± 0.006 | 0.822* ± 0.006 | 0.792 ± 0.006 | 0.870* ± 0.018 | 0.950* ± 0.006 |
| Pooling | 0.928 ± 0.002 | 0.895* ± 0.003 | 0.898 ± 0.003 | 0.977 ± 0.000 | 0.948 ± 0.002 | 0.879 ± 0.005 | 0.821 ± 0.006 | 0.884 ± 0.010 | 0.979 ± 0.002 |
| Joint confusion matrix | 0.928* ± 0.002 | 0.890* ± 0.010 | 0.892* ± 0.006 | 0.982 ± 0.003 | 0.951 ± 0.010 | 0.893 ± 0.001 | 0.833 ± 0.016 | 0.855* ± 0.027 | 0.981 ± 0.007 |
| TraceReg | 0.928* ± 0.005 | 0.892* ± 0.015 | 0.893* ± 0.009 | 0.980 ± 0.004 | 0.951 ± 0.006 | 0.892 ± 0.002 | 0.833 ± 0.012 | 0.862* ± 0.041 | 0.979 ± 0.005 |
| MBEM | 0.928 ± 0.002 | 0.891* ± 0.003 | 0.896 ± 0.004 | 0.977 ± 0.001 | 0.947 ± 0.003 | 0.881 ± 0.004 | 0.821 ± 0.012 | 0.870* ± 0.018 | 0.982 ± 0.002 |
| CoNAL | 0.925* ± 0.005 | 0.881* ± 0.008 | 0.891* ± 0.010 | 0.980 ± 0.001 | 0.950 ± 0.005 | 0.880 ± 0.010 | 0.838 ± 0.018 | 0.826* ± 0.018 | 0.981 ± 0.000 |
| UnionNet | 0.928* ± 0.005 | 0.889* ± 0.010 | 0.897* ± 0.008 | 0.978 ± 0.002 | 0.952 ± 0.003 | 0.880 ± 0.011 | 0.842 ± 0.016 | 0.848* ± 0.018 | 0.979 ± 0.002 |
| GeoCrowdNet (W) | 0.924* ± 0.005 | 0.883* ± 0.008 | 0.889* ± 0.009 | 0.977 ± 0.001 | 0.944 ± 0.004 | 0.873* ± 0.007 | 0.829 ± 0.021 | 0.841* ± 0.027 | 0.979 ± 0.002 |
| CrowdAR | 0.928* ± 0.007 | 0.890* ± 0.013 | 0.895* ± 0.011 | 0.979 ± 0.001 | 0.950 ± 0.004 | 0.884 ± 0.009 | 0.833 ± 0.012 | 0.855* ± 0.027 | 0.981 ± 0.000 |
| Filter-and-retrain | 0.923 ± 0.006 | 0.866* ± 0.015 | 0.885 ± 0.009 | 0.973 ± 0.005 | 0.941 ± 0.008 | 0.883 ± 0.009 | **0.867** ± 0.006 | 0.746* ± 0.041 | **0.984** ± 0.002 |
| StyleBridge (ours) | **0.941** ± 0.003 | **0.921** ± 0.007 | **0.917** ± 0.005 | **0.983** ± 0.001 | **0.954** ± 0.004 | **0.900** ± 0.007 | 0.850 ± 0.010 | **0.935** ± 0.018 | 0.977 ± 0.002 |

Table 9 gives the per-class recall for both architectures and every evaluation set. On P1's and P2's slides StyleBridge mainly raises adenoma recall without lowering carcinoma recall. On P3's slides it raises adenoma recall and lowers carcinoma recall, as expected from the style of P3 described in the main text.

**Table 9.** Per-class recall (non-neoplastic / adenoma / carcinoma), mean of three repeats

| Architecture | Approach | First pathologist (P1+P2) | P1 | P2 | P3 |
|---|---|---|---|---|---|
| Attention MIL | Own data | .838/.949/.968 | .823/.966/.971 | .847/.922/.966 | .901/.463/.796 |
|  | Pooling | .833/.913/.979 | .854/.885/.983 | .819/.961/.977 | .832/.531/.752 |
|  | Joint confusion matrix | .833/.906/.987 | .854/.874/1.00 | .819/.961/.982 | .802/.592/.676 |
|  | Filter-and-retrain | .846/.848/.989 | .906/.816/1.00 | .806/.902/.984 | .865/.571/.739 |
|  | StyleBridge | .854/.957/.984 | .875/.943/1.00 | .840/.980/.977 | .829/.816/.550 |
| Transformer MIL | Own data | .792/.870/.950 | .792/.920/.948 | .792/.784/.950 | .865/.238/.849 |
|  | Pooling | .821/.884/.979 | .833/.897/.994 | .812/.863/.973 | .790/.361/.835 |
|  | Joint confusion matrix | .833/.855/.981 | .833/.874/.989 | .833/.824/.977 | .814/.510/.736 |
|  | Filter-and-retrain | .867/.746/.984 | .938/.736/.977 | .819/.765/.986 | .802/.408/.817 |
|  | StyleBridge | .850/.935/.977 | .844/.920/.983 | .854/.961/.975 | .859/.701/.598 |

Table 10 gives the results when the label sources are grouped by pathologist. P1 and P2 are two annotation sets of the first pathologist. In the full method the table of P1 is estimated mainly from the reader of P2, and the reverse. In the second row the tables of P1 and P2 are estimated from the reader of P3 alone; readers, weights, the table of P3 and the training of the classifier are unchanged. In the third row P1 and P2 form one label source with one table, estimated from the reader of P3, and the table of P3 is estimated from one reader trained on all slides of P1 and P2; with two sources the compatibility weights are equal. In the second row no entry of the tables of P1 and P2 differs from the full method by more than 0.09, and in the third row the table of P3 again maps 60% of the adenomas under the common standard to carcinoma.

**Table 10.** Grouping of the label sources on the gastric data (attention MIL; three runs, five folds). Columns 2–8: standard of the first pathologist (n=332). BA on P3: balanced accuracy on the slides of P3 against P3's labels (n=348). Last column: difference to the full method in balanced accuracy on the standard of the first pathologist, with 95% confidence interval (bootstrap over cases)

| Estimation of the style tables | Accuracy | Bal. acc. | Macro-F1 | AUROC | AUPRC | QWK | Adenoma recall | BA on P3 | Difference |
|---|---|---|---|---|---|---|---|---|---|
| Full method | 0.949 ± 0.002 | 0.932 ± 0.006 | 0.928 ± 0.006 | 0.990 ± 0.000 | 0.966 ± 0.001 | 0.907 ± 0.001 | 0.957 ± 0.018 | 0.732 ± 0.002 | – |
| Tables of P1 and P2 from the reader of P3 alone | 0.950 ± 0.001 | 0.934 ± 0.001 | 0.929 ± 0.003 | 0.990 ± 0.000 | 0.966 ± 0.002 | 0.912 ± 0.001 | 0.971 ± 0.010 | 0.735 ± 0.007 | +0.003 [-0.006,+0.014] |
| P1 and P2 merged into one label source | 0.950 ± 0.004 | 0.931 ± 0.008 | 0.929 ± 0.006 | 0.989 ± 0.000 | 0.963 ± 0.002 | 0.910 ± 0.005 | 0.949 ± 0.020 | 0.742 ± 0.012 | 0.000 [-0.007,+0.004] |

## Ablation details and numeric choices

In the ablation of the main text (Table 4), the single table of the fifth row is fitted with the same EM on the readings q_-d of the training slides of all pathologists together. In the sixth row the tables are the row-softmax of logits initialised at log T_d and trained with the classifier (learning rate 3×10<sup>−2</sup>, no weight decay, as for the joint confusion matrix). The initialisation of the network and the sampling order are those of the full method.

Fig. 7 of the paper shows the balanced accuracy for the two numeric choices. The temperature λ divides the exponent of the compatibility weights, w_e=exp(−(s_e − min_f s_f) / (λ sd(s))). The smoothing α is changed wherever a table is fitted (compatibility and style tables). One value is changed at a time, and readers, seeds and classifier are those of the main experiments. When the EM is started from a uniform table (every entry 1/K) or from a random table (rows drawn from a flat Dirichlet distribution) instead of 0.6I+0.08, every style table and every incompatibility s_e agrees with the one of the main experiments to within 10<sup>−15</sup>, in all 15 fold-runs on the gastric data and all three runs on CrowdGleason, so the classifier and all results are identical.

## Label alteration

**Table 11.** Altering the training labels of P2 (attention MIL, balanced accuracy averaged over the three sets; three runs). w_2: weight of P2

| Alteration | w_2 | Own data | Pooling | Joint conf. matrix | Filter-and-retrain | StyleBridge |
|---|---|---|---|---|---|---|
| None | 0.73 | 0.850 | 0.844 | 0.840 | 0.843 | **0.868** |
| Random, 30% | 0.06 | 0.777 | 0.788 | 0.796 | 0.814 | **0.830** |
| Random, 60% | 0.06 | 0.674 | 0.701 | 0.753 | 0.735 | **0.804** |
| Adenoma → carcinoma | 0.77 | 0.751 | 0.744 | 0.781 | 0.754 | **0.795** |

## CrowdGleason: construction and training

CrowdGleason provides 13,824 training and 2,327 validation patches from 842 slides, each labelled by one to seven of seven pathologists in training (5,836 patches by one, 5,612 by two, 4,703 by three or more), and 2,926 test patches from 232 slides labelled by all seven, with an expert reference (non-cancerous 2,157, Gleason pattern 3 548, pattern 4 164, pattern 5 57). Slides are counted by the identifier in the patch file names, the only slide information distributed with the patches. The dataset description states 783 and 262 whole-slide images for these two parts. We merged the training and validation patches and removed the 42 identifiers that also occur in the test set. Each remaining slide was assigned to the pathologist who had labelled most of its patches (ties broken at random with the seed of the run), and only that pathologist's labels on the slide were kept.

Each patch is represented by its UNI2-h embedding (patch resized to 224 pixels). Every model is Linear(1536,64)–ReLU–Dropout(0.5)–Linear(64,4), trained with AdamW (learning rate 10<sup>−3</sup>, weight decay 10<sup>−2</sup>, cosine schedule, 15 epochs, batches of 64, class-balanced sampling). As for the gastric data, each model is an ensemble of three networks and each experiment is repeated with three seed offsets. Readers, style tables, weights, the joint confusion matrix (4×4 per pathologist) and filter-and-retrain follow Table 6, with cross-fitting grouped by slide. Filter-and-retrain removed 22–23% of the training patches. The upper reference is the same classifier trained on the Dawid–Skene aggregate supplied with the dataset for all 15,007 patches. Confidence intervals are from a paired bootstrap over the 232 test slides (1,000 resamples).

Table 12 gives the results of all compared methods on the test patches on which the seven pathologists agree and on those on which at least two of their labels differ.

**Table 12.** CrowdGleason test patches with and without disagreement between the seven pathologists (mean ± SD over three runs). Last column: difference of StyleBridge to the method in balanced accuracy on the patches with disagreement, with 95% confidence interval (paired bootstrap over the 232 test slides)

| Method | All agree (n=454): Accuracy | At least two labels differ (n=2,472): Accuracy | At least two labels differ (n=2,472): Bal. acc. | At least two labels differ (n=2,472): StyleBridge - method (bal. acc.) |
|---|---|---|---|---|
| Pooling | 0.955 ± 0.005 | 0.717 ± 0.003 | 0.683 ± 0.010 | +0.101 [+0.074,+0.129] |
| Joint confusion matrix | 0.976 ± 0.004 | 0.853 ± 0.001 | 0.740 ± 0.004 | +0.043 [+0.019,+0.062] |
| TraceReg | 0.979 ± 0.001 | 0.851 ± 0.002 | 0.741 ± 0.007 | +0.043 [+0.024,+0.058] |
| MBEM | 0.971 ± 0.003 | 0.793 ± 0.009 | 0.724 ± 0.003 | +0.060 [+0.030,+0.089] |
| CoNAL | 0.965 ± 0.010 | 0.749 ± 0.004 | 0.713 ± 0.004 | +0.071 [+0.046,+0.095] |
| UnionNet | 0.952 ± 0.005 | 0.698 ± 0.008 | 0.680 ± 0.003 | +0.103 [+0.073,+0.138] |
| GeoCrowdNet (F) | 0.964 ± 0.006 | 0.757 ± 0.003 | 0.713 ± 0.008 | +0.071 [+0.042,+0.101] |
| GeoCrowdNet (W) | 0.963 ± 0.005 | 0.763 ± 0.002 | 0.716 ± 0.005 | +0.068 [+0.043,+0.094] |
| MaDL | 0.959 ± 0.022 | 0.644 ± 0.246 | 0.694 ± 0.096 | +0.089 [+0.067,+0.115] |
| CrowdAR | 0.967 ± 0.009 | 0.761 ± 0.001 | 0.718 ± 0.008 | +0.066 [+0.041,+0.090] |
| Annot-Mix | 0.973 ± 0.001 | 0.803 ± 0.003 | 0.710 ± 0.008 | +0.073 [+0.051,+0.100] |
| COINNet | 0.968 ± 0.007 | 0.765 ± 0.005 | 0.700 ± 0.009 | +0.084 [+0.055,+0.114] |
| Filter-and-retrain | 0.969 ± 0.009 | 0.782 ± 0.007 | 0.720 ± 0.010 | +0.064 [+0.038,+0.093] |
| StyleBridge (ours) | **0.981** ± 0.003 | **0.865** ± 0.001 | **0.783** ± 0.007 | – |

## REG2026: construction and training

REG2026 is distributed through the Registry of Open Data on AWS under a CC BY-NC-SA licence, as single-resolution TIFF files with one diagnostic report per slide. Its training portion contains 1,757 stomach slides. We used all 1,585 endoscopic biopsies whose report diagnosis is non-neoplastic (chronic gastritis 238, chronic active gastritis 93, fundic gland polyp 8, amyloidosis 2), adenoma (tubular adenoma with low-grade dysplasia 447 and with high-grade dysplasia 28, foveolar-type adenoma 5) or adenocarcinoma (764; well, moderately and poorly differentiated in 173, 309 and 251, poorly cohesive or mucinous carcinoma without a grade in 31). We excluded 151 biopsies with other tumours, mostly lymphoma, and 21 resection or polypectomy specimens. The class of each slide was read from the diagnosis of its report and fixed before any model was applied. The four contributing institutions provide 1,358, 151, 64 and 12 of the slides.

Fields and features follow the paper (128 μm fields, UNI2-h). Two properties of the files were handled before any prediction was examined. First, most files of one institution (58 of 64) store luminance–chrominance data under an RGB tag, so that the background is not white. These files were detected from the absence of white pixels in the thumbnail and converted to RGB. Second, the pixel-size tag is missing or implausible for three institutions. For these we determined the pixel size (0.25 or 0.5 μm) from the characteristic scale of the nuclei (scale-normalised Laplacian of Gaussian of the haematoxylin channel), which separates the two pixel sizes on slides of the largest institution with valid tags (2.5–3.9 pixels at 0.5 μm, 5.5–6.5 pixels at 0.25 μm). This gave 0.5 μm for the institutions with 151 and 64 slides (eight slides measured in each, 2.9–4.2 pixels) and a pixel size per slide for the institution with 12 slides (six slides at each).

The preprocessing step of the paper was applied with the contributing institution as the unit: a model trained on the pooled gastric labels marks the fields to which it assigns a non-neoplastic probability above 0.9, and the features of each institution are translated so that the mean of these fields matches the training reference. This uses no label of REG2026 and is the same for every approach. Every approach was trained on all 680 G1/G3/G5 slides as in Table 6, in three runs with different seed offsets, and a slide is assigned its most probable class. Confidence intervals come from a bootstrap over slides of the three-run mean (1,000 resamples).

## Controlled benchmark (PANDA): settings

The 2,975 slides are drawn with at most 250 slides per provider and grade. A slide with more than 256 fields is represented by 256 fields drawn at random.

A simulated pathologist has three properties. 

- Style. An over-grading pathologist writes one grade higher with probability s (benign → grade 1 with s/2); an under-grading pathologist one grade lower.
- Stability. With probability p_near a neighbouring grade is written, with probability p_far an arbitrary grade: high (0.05, 0.01), medium (0.20, 0.02), low (0.35, 0.05).
- Assignment. Pathologists label disjoint slides. With three pathologists, the altered pathologist labels a share of the slides (one third or one half), tied to one provider with strength ρ (ρ=1: as far as possible from one provider; ρ=0: balanced); the other two split the rest. With D=5 or 8, pathologist k labels an equal share, 80% of it from provider k mod 2.

Table 13 lists the designs. Each design is drawn six times with three pathologists and three times with five or eight; a draw, with its own test set, assignment and written labels, is one setting. The 15 designs with altered pathologists and no shared bias give 48, 12 and 9 settings, 69 in total. Table 13 gives the results of the three-pathologist designs one by one. Training differs from Table 6 in three points: the readers are ensembles of two networks; the folds of the cross-fitting are drawn at random over slides; and filter-and-retrain removes a slide when its written grade is more than 1.5 grades away from the expected grade of the out-of-fold prediction.

**Table 13.** PANDA designs and results per design (six draws each with three pathologists, three with D=5 or 8; a draw is one setting; D: number of pathologists). Results: QWK / balanced accuracy against the true grade, mean over the draws, best in bold. > Pooling: settings in which StyleBridge has a higher balanced accuracy than pooling. Weight: mean compatibility weight of the altered / unaltered pathologists. Clean-label reference with three pathologists: 0.908 / 0.704

| D | Design | Altered pathologist(s): style s, stability, share, tie | Pooling | Joint conf. matrix | Filter-and-retrain | StyleBridge | > Pooling | Weight |
|---|---|---|---|---|---|---|---|---|
| 3 | Over-grader, medium stab., tied | s=+0.5, medium, 1/3, ρ=1 | 0.892/0.661 | 0.898/0.679 | 0.894/0.653 | **0.902**/**0.689** | 6/6 | 0.06 / 0.47 |
| 3 | Over-grader, medium stab., not tied | s=+0.5, medium, 1/3, ρ=0 | 0.898/0.671 | 0.901/0.678 | **0.904**/0.679 | 0.899/**0.682** | 5/6 | 0.06 / 0.47 |
| 3 | Over-grader only (stable), tied | s=+0.5, high, 1/3, ρ=1 | 0.898/0.664 | 0.899/0.670 | 0.893/0.661 | **0.902**/**0.685** | 5/6 | 0.06 / 0.47 |
| 3 | Unstable only, tied | s=0, low, 1/3, ρ=1 | 0.896/0.677 | **0.900**/0.683 | 0.897/0.677 | 0.899/**0.688** | 5/6 | 0.06 / 0.47 |
| 3 | None (all alike) | none | **0.904**/0.698 | **0.905**/**0.699** | 0.904/0.698 | 0.903/0.694 | 0/6 | – / 0.33 |
| 3 | Under-grader, medium stab., tied | s=-0.5, medium, 1/3, ρ=1 | 0.884/0.649 | 0.897/0.673 | 0.893/0.655 | **0.900**/**0.682** | 6/6 | 0.06 / 0.47 |
| 3 | Over-grader, medium stab., half of slides | s=+0.5, medium, 1/2, ρ=1 | 0.880/0.634 | **0.893**/**0.651** | 0.884/0.636 | 0.879/0.627 | 2/6 | 0.06 / 0.47 |
| 3 | Over-grader only, half of slides | s=+0.5, high, 1/2, ρ=1 | 0.890/0.639 | 0.892/**0.650** | 0.888/0.636 | **0.893**/0.647 | 5/6 | 0.06 / 0.47 |
| 3 | Strong over-grader, half of slides | s=+0.8, high, 1/2, ρ=1 | 0.865/0.574 | 0.876/0.595 | 0.863/0.564 | **0.889**/**0.630** | 6/6 | 0.06 / 0.47 |
| 3 | Two share the bias (limit case) | two pathologists with s=+0.5, high | 0.890/0.628 | 0.891/0.642 | 0.890/0.629 | **0.899**/**0.653** | 6/6 | 0.24 / 0.52 |
| 5 | One over-grader | one with s=+0.5, medium | **0.913**/0.685 | 0.910/**0.694** | 0.911/0.683 | 0.910/**0.694** | 3/3 | 0.02 / 0.24 |
| 5 | Two over-graders | two with s=+0.5, medium | 0.902/0.666 | 0.905/0.685 | 0.903/0.660 | **0.907**/**0.693** | 3/3 | 0.04 / 0.31 |
| 5 | One over-, one under-grader | s=+0.5 and s=-0.5, medium | 0.899/0.666 | **0.901**/0.683 | 0.898/0.676 | **0.901**/**0.690** | 3/3 | 0.04 / 0.30 |
| 5 | One strong over-grader | s=+0.8, high | 0.903/0.677 | **0.910**/**0.701** | 0.901/0.669 | 0.909/0.694 | 3/3 | 0.02 / 0.24 |
| 5 | None (all alike) | none | **0.910**/**0.703** | 0.909/0.700 | 0.908/0.693 | 0.909/0.700 | 1/3 | – / 0.20 |
| 5 | Three share the bias (limit case) | three with s=+0.5, high | 0.896/0.647 | **0.902**/0.661 | 0.895/0.653 | 0.901/**0.673** | 3/3 | 0.07 / 0.39 |
| 8 | One over-grader | one with s=+0.5, medium | **0.912**/0.697 | 0.909/0.698 | 0.907/0.692 | 0.909/**0.707** | 3/3 | 0.01 / 0.14 |
| 8 | Three over-graders | three with s=+0.5, medium | 0.901/0.671 | 0.908/**0.689** | **0.909**/0.677 | 0.906/0.686 | 3/3 | 0.03 / 0.18 |
| 8 | Two over-, one under-grader | s=+0.5 (two), s=-0.5 (one), medium | 0.893/0.679 | 0.900/0.679 | **0.901**/0.671 | **0.901**/**0.690** | 3/3 | 0.03 / 0.18 |
