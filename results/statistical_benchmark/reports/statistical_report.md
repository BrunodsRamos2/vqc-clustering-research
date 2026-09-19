# Relatório de Validação Estatística & Grade de Gammas (N = 30 Execuções)

## Tabela de Desempenho Médio ± Desvio Padrão (Melhor Configuração de Gamma por Modelo)

|                                              |   ('mean', 'ari') |   ('mean', 'nmi') |   ('mean', 'silhouette') |   ('std', 'ari') |   ('std', 'nmi') |   ('std', 'silhouette') |
|:---------------------------------------------|------------------:|------------------:|-------------------------:|-----------------:|-----------------:|------------------------:|
| ('blobs', 'k_means', 1.0)                    |        0.89126    |       0.894952    |                0.673937  |      0.1755      |      0.158486    |             0.125254    |
| ('blobs', 'quantum_euclidean', 10.0)         |        0.88918    |       0.895685    |                0.67208   |      0.18504     |      0.161238    |             0.12844     |
| ('blobs', 'spectral_knn', 1.0)               |        0.891345   |       0.897148    |                0.673165  |      0.174884    |      0.156733    |             0.126065    |
| ('blobs', 'ukml_classical', 0.01)            |        0.884556   |       0.903099    |                0.675823  |      0.192476    |      0.149801    |             0.12826     |
| ('blobs', 'uqvl_ka_geodesic', 10.0)          |        0.890458   |       0.895777    |                0.671447  |      0.181764    |      0.160956    |             0.128831    |
| ('breast_cancer', 'k_means', 1.0)            |        0.428681   |       0.403405    |                0.433245  |      0.178589    |      0.169656    |             0.0626518   |
| ('breast_cancer', 'quantum_euclidean', 10.0) |        0.498388   |       0.452122    |                0.409058  |      0.188414    |      0.165878    |             0.0673885   |
| ('breast_cancer', 'spectral_knn', 1.0)       |        0.316134   |       0.375988    |                0.250974  |      0.18355     |      0.129618    |             0.0691317   |
| ('breast_cancer', 'ukml_classical', 1.0)     |        0.091626   |       0.121401    |                0.472093  |      0.115191    |      0.114699    |             0.0933336   |
| ('breast_cancer', 'uqvl_ka_geodesic', 10.0)  |        0.517727   |       0.470125    |                0.408304  |      0.152783    |      0.136327    |             0.0632487   |
| ('circles', 'k_means', 1.0)                  |       -0.00485682 |       0.000137164 |                0.355193  |      0.000211708 |      0.000152071 |             0.00437876  |
| ('circles', 'quantum_euclidean', 0.01)       |        0.022519   |       0.0259389   |                0.279322  |      0.0525213   |      0.0510091   |             0.0778963   |
| ('circles', 'spectral_knn', 1.0)             |        1          |       1           |                0.107933  |      0           |      0           |             0.00241521  |
| ('circles', 'ukml_classical', 0.01)          |        1          |       1           |                0.107933  |      0           |      0           |             0.00241521  |
| ('circles', 'uqvl_ka_geodesic', 10.0)        |        0.990138   |       0.989017    |                0.10946   |      0.0540143   |      0.0601551   |             0.00943647  |
| ('digits', 'k_means', 1.0)                   |        0.513139   |       0.668927    |                0.34942   |      0.0586467   |      0.0354096   |             0.0191979   |
| ('digits', 'quantum_euclidean', 10.0)        |        0.481414   |       0.661398    |                0.324251  |      0.0599662   |      0.0375177   |             0.0247964   |
| ('digits', 'spectral_knn', 1.0)              |        0.50425    |       0.67552     |                0.323555  |      0.0534351   |      0.0394439   |             0.0255725   |
| ('digits', 'ukml_classical', 1.0)            |        0.426613   |       0.663032    |                0.30481   |      0.0912012   |      0.0521182   |             0.0583328   |
| ('digits', 'uqvl_ka_geodesic', 10.0)         |        0.483775   |       0.663244    |                0.322956  |      0.0742876   |      0.0469003   |             0.0233878   |
| ('ecoli', 'k_means', 1.0)                    |        0.413908   |       0.591212    |                0.26852   |      0.0478656   |      0.0398552   |             0.0135368   |
| ('ecoli', 'quantum_euclidean', 10.0)         |        0.401892   |       0.575569    |                0.249156  |      0.0397982   |      0.0288382   |             0.0123305   |
| ('ecoli', 'spectral_knn', 1.0)               |        0.383652   |       0.577396    |                0.252691  |      0.0382591   |      0.0370773   |             0.01519     |
| ('ecoli', 'ukml_classical', 10.0)            |        0.642517   |       0.648118    |                0.24475   |      0.100554    |      0.0524665   |             0.0505098   |
| ('ecoli', 'uqvl_ka_geodesic', 10.0)          |        0.414705   |       0.577448    |                0.24307   |      0.0601647   |      0.0342284   |             0.0162487   |
| ('glass', 'k_means', 1.0)                    |        0.258454   |       0.404514    |                0.472574  |      0.00978231  |      0.0118296   |             0.0073429   |
| ('glass', 'quantum_euclidean', 10.0)         |        0.202444   |       0.349026    |                0.505681  |      0.0171171   |      0.0242658   |             0.0375911   |
| ('glass', 'spectral_knn', 1.0)               |        0.149644   |       0.316126    |                0.173629  |      0.0115594   |      0.0098849   |             0.0209337   |
| ('glass', 'ukml_classical', 0.01)            |        0.0957117  |       0.235432    |                0.153481  |      0.0505053   |      0.0770441   |             0.103678    |
| ('glass', 'uqvl_ka_geodesic', 0.1)           |        0.200949   |       0.345516    |                0.474546  |      0.0251597   |      0.0305874   |             0.0515482   |
| ('ionosphere', 'k_means', 1.0)               |        0.161245   |       0.123902    |                0.381367  |      0.0333287   |      0.0263523   |             0.0179244   |
| ('ionosphere', 'quantum_euclidean', 0.01)    |        0.16887    |       0.126555    |                0.319444  |      0.10404     |      0.0664378   |             0.0510937   |
| ('ionosphere', 'spectral_knn', 1.0)          |        0.153331   |       0.119317    |                0.37766   |      0.0374808   |      0.0272238   |             0.020537    |
| ('ionosphere', 'ukml_classical', 0.01)       |       -0.0357044  |       0.0771205   |                0.357101  |      0.0322491   |      0.0340921   |             0.0336826   |
| ('ionosphere', 'uqvl_ka_geodesic', 0.01)     |        0.16887    |       0.126555    |                0.319444  |      0.10404     |      0.0664378   |             0.0510937   |
| ('iris', 'k_means', 1.0)                     |        0.716342   |       0.741912    |                0.504769  |      1.1292e-16  |      2.25841e-16 |             0           |
| ('iris', 'quantum_euclidean', 10.0)          |        0.733609   |       0.779141    |                0.506375  |      0.0163495   |      0.0177565   |             0.00181864  |
| ('iris', 'spectral_knn', 1.0)                |        0.744526   |       0.777663    |                0.506612  |      2.25841e-16 |      2.0513e-16  |             1.1292e-16  |
| ('iris', 'ukml_classical', 0.01)             |        0.563751   |       0.717464    |                0.485566  |      0           |      2.25841e-16 |             1.1292e-16  |
| ('iris', 'uqvl_ka_geodesic', 10.0)           |        0.75407    |       0.798502    |                0.506293  |      0.0134952   |      0.0162803   |             0.00205543  |
| ('moons', 'k_means', 1.0)                    |        0.502223   |       0.403882    |                0.496641  |      0.0177389   |      0.0162444   |             0.00416598  |
| ('moons', 'quantum_euclidean', 10.0)         |        0.561283   |       0.459951    |                0.493812  |      0.0337985   |      0.0333003   |             0.00581144  |
| ('moons', 'spectral_knn', 1.0)               |        0.973475   |       0.967029    |                0.393742  |      0.0719509   |      0.085884    |             0.0190792   |
| ('moons', 'ukml_classical', 0.1)             |        1          |       1           |                0.386512  |      0           |      0           |             0.00412502  |
| ('moons', 'uqvl_ka_geodesic', 10.0)          |        0.963849   |       0.954812    |                0.395348  |      0.0894706   |      0.099664    |             0.0197567   |
| ('parkinsons', 'k_means', 1.0)               |       -0.00357165 |       0.000397872 |                0.466131  |      0.0064929   |      0.000721361 |             0.0897582   |
| ('parkinsons', 'quantum_euclidean', 0.1)     |        0.134002   |       0.0746125   |                0.288397  |      0.128594    |      0.0766842   |             0.0435964   |
| ('parkinsons', 'spectral_knn', 1.0)          |       -0.0198913  |       0.00350715  |                0.306016  |      3.52876e-18 |      4.41095e-19 |             5.64601e-17 |
| ('parkinsons', 'ukml_classical', 0.01)       |        0.0341922  |       0.0192899   |                0.578064  |      1.4115e-17  |      7.05752e-18 |             1.1292e-16  |
| ('parkinsons', 'uqvl_ka_geodesic', 0.1)      |        0.120842   |       0.0693214   |                0.282058  |      0.128866    |      0.0765651   |             0.0387879   |
| ('pinwheel_2d', 'k_means', 1.0)              |        0.959027   |       0.949441    |                0.585323  |      0.0544671   |      0.0573964   |             0.00545297  |
| ('pinwheel_2d', 'quantum_euclidean', 10.0)   |        0.931098   |       0.921542    |                0.581586  |      0.0732479   |      0.0732801   |             0.00902872  |
| ('pinwheel_2d', 'spectral_knn', 1.0)         |        0.942918   |       0.936035    |                0.582264  |      0.0774768   |      0.0702805   |             0.0112364   |
| ('pinwheel_2d', 'ukml_classical', 0.01)      |        0.965097   |       0.958059    |                0.584446  |      0.0411439   |      0.0431831   |             0.00677049  |
| ('pinwheel_2d', 'uqvl_ka_geodesic', 10.0)    |        0.813845   |       0.838803    |                0.547632  |      0.19538     |      0.145468    |             0.0524146   |
| ('sonar', 'k_means', 1.0)                    |        0.00845162 |       0.0112099   |                0.214959  |      0.00548282  |      0.00395371  |             0.00369892  |
| ('sonar', 'quantum_euclidean', 0.1)          |        0.0215732  |       0.0229047   |                0.155236  |      0.0290134   |      0.0261627   |             0.0268719   |
| ('sonar', 'spectral_knn', 1.0)               |       -0.00314831 |       0.00239242  |                0.209337  |      0.00236283  |      0.00236906  |             0.00391744  |
| ('sonar', 'ukml_classical', 10.0)            |       -0.00327942 |       0.0117533   |                0.259297  |      0.00195661  |      0.00785113  |             0.0327596   |
| ('sonar', 'uqvl_ka_geodesic', 0.1)           |        0.0215296  |       0.0228773   |                0.155309  |      0.029048    |      0.0261853   |             0.0268431   |
| ('three_circles', 'k_means', 1.0)            |       -0.00966047 |       0.000546935 |                0.303478  |      0.000771196 |      0.000731051 |             0.00342608  |
| ('three_circles', 'quantum_euclidean', 10.0) |        0.291386   |       0.335877    |                0.278871  |      0.112578    |      0.124273    |             0.0299623   |
| ('three_circles', 'spectral_knn', 1.0)       |        0.491069   |       0.572041    |                0.197575  |      0.00730552  |      0.0136088   |             0.00565663  |
| ('three_circles', 'ukml_classical', 0.01)    |        0.873456   |       0.899766    |                0.0621334 |      0.155977    |      0.117679    |             0.0326347   |
| ('three_circles', 'uqvl_ka_geodesic', 10.0)  |        0.398707   |       0.458916    |                0.20173   |      0.0697418   |      0.0817981   |             0.0872005   |
| ('varied', 'k_means', 1.0)                   |        0.769296   |       0.8         |                0.658018  |      0.169024    |      0.127776    |             0.0806201   |
| ('varied', 'quantum_euclidean', 10.0)        |        0.784091   |       0.817005    |                0.657131  |      0.174915    |      0.129653    |             0.0819093   |
| ('varied', 'spectral_knn', 1.0)              |        0.837649   |       0.850873    |                0.630976  |      0.192757    |      0.160332    |             0.114932    |
| ('varied', 'ukml_classical', 0.1)            |        0.715906   |       0.762657    |                0.592511  |      0.276496    |      0.232078    |             0.175091    |
| ('varied', 'uqvl_ka_geodesic', 10.0)         |        0.790868   |       0.825616    |                0.653088  |      0.17767     |      0.13339     |             0.0829261   |
| ('vehicle', 'k_means', 1.0)                  |        0.0986126  |       0.145222    |                0.345519  |      0.0297365   |      0.0330976   |             0.0433445   |
| ('vehicle', 'quantum_euclidean', 10.0)       |        0.0993048  |       0.147003    |                0.316211  |      0.0352546   |      0.0380718   |             0.0375252   |
| ('vehicle', 'spectral_knn', 1.0)             |        0.0950134  |       0.136723    |                0.301085  |      0.0330338   |      0.0349387   |             0.0405255   |
| ('vehicle', 'ukml_classical', 0.01)          |        0.0934992  |       0.147786    |                0.317502  |      0.0315875   |      0.0311608   |             0.0398543   |
| ('vehicle', 'uqvl_ka_geodesic', 10.0)        |        0.103652   |       0.153279    |                0.314304  |      0.0326986   |      0.0369477   |             0.0395934   |
| ('wine', 'k_means', 1.0)                     |        0.597557   |       0.620363    |                0.318064  |      0.0256294   |      0.0254212   |             0.0031953   |
| ('wine', 'quantum_euclidean', 10.0)          |        0.56146    |       0.614695    |                0.319453  |      0.0280757   |      0.0305635   |             0.00257549  |
| ('wine', 'spectral_knn', 1.0)                |        0.572915   |       0.616203    |                0.309621  |      0.00327257  |      0.00223663  |             0.000471486 |
| ('wine', 'ukml_classical', 0.1)              |        0.541678   |       0.612764    |                0.322042  |      2.25841e-16 |      1.93398e-16 |             0           |
| ('wine', 'uqvl_ka_geodesic', 10.0)           |        0.558451   |       0.603686    |                0.320308  |      0.0306022   |      0.0319251   |             0.0022126   |

## Testes de Significância Estatística (p-valores entre as Melhores Configurações)

| dataset       | comparison                                              | metric     | test_name            |     p_value | significance   |
|:--------------|:--------------------------------------------------------|:-----------|:---------------------|------------:|:---------------|
| moons         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Wilcoxon signed-rank | 1.65415e-06 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Wilcoxon signed-rank | 1.65415e-06 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Wilcoxon signed-rank | 0.755306    | ns             |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.688646    | ns             |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.789675    | ns             |
| moons         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | ari        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | nmi        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | silhouette | Wilcoxon signed-rank | 0.0117187   | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 1.7246e-06  | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 1.7246e-06  | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Wilcoxon signed-rank | 1.57904e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Wilcoxon signed-rank | 1.50487e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=0.01) | ari        | Wilcoxon signed-rank | 1.73222e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=0.01) | nmi        | Wilcoxon signed-rank | 1.73222e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=0.01) | silhouette | Wilcoxon signed-rank | 3.72529e-09 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Wilcoxon signed-rank | 0.000382499 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Paired t-test        | 0.000195491 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 0.000325873 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Wilcoxon signed-rank | 0.000300963 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.000355039 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.000132161 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.000664738 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.000602179 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 0.0010053   | **             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.00648865  | **             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.0138122   | *              |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.00720909  | **             |
| varied        | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Paired t-test        | 0.000913132 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Paired t-test        | 0.000130428 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 0.0720278   | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Wilcoxon signed-rank | 0.00202956  | **             |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.0199358   | *              |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.00390527  | **             |
| varied        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | ari        | Wilcoxon signed-rank | 0.101373    | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | nmi        | Wilcoxon signed-rank | 0.0388073   | *              |
| varied        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | silhouette | Wilcoxon signed-rank | 0.0305989   | *              |
| varied        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 0.217207    | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 0.0619159   | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.0370045   | *              |
| iris          | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Wilcoxon signed-rank | 9.68126e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Wilcoxon signed-rank | 2.03644e-06 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 2.67031e-05 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Wilcoxon signed-rank | 0.000551141 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 5.91434e-05 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.020833    | *              |
| iris          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 1.39955e-06 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 1.99571e-06 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.000108109 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.750047    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Paired t-test        | 2.70954e-06 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Wilcoxon signed-rank | 0.040697    | *              |
| wine          | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Paired t-test        | 0.00415458  | **             |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Paired t-test        | 0.0172591   | *              |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Paired t-test        | 0.0438061   | *              |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Paired t-test        | 2.04084e-21 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | ari        | Paired t-test        | 0.00547109  | **             |
| wine          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | nmi        | Paired t-test        | 0.130202    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | silhouette | Paired t-test        | 0.000179696 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.633877    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 0.301569    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.127525    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Paired t-test        | 0.00264938  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Paired t-test        | 0.00241652  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 0.0113031   | *              |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Paired t-test        | 6.56177e-05 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Paired t-test        | 0.00216472  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Paired t-test        | 7.45635e-12 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | ari        | Paired t-test        | 5.21793e-14 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | nmi        | Paired t-test        | 3.44404e-12 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | silhouette | Paired t-test        | 0.00179738  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.446912    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.328338    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.381172    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Paired t-test        | 0.000499038 | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Paired t-test        | 0.244264    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Paired t-test        | 7.67323e-11 | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Paired t-test        | 0.0760769   | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Paired t-test        | 0.0577957   | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Paired t-test        | 0.847103    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | ari        | Paired t-test        | 0.000569716 | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | nmi        | Paired t-test        | 0.9803      | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | silhouette | Wilcoxon signed-rank | 0.289366    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.779007    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 0.280087    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.702245    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Wilcoxon signed-rank | 0.909561    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Wilcoxon signed-rank | 0.82028     | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 0.0608927   | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Wilcoxon signed-rank | 0.806766    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.550924    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.382352    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.396726    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.172848    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 0.271948    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 0.530285    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 1           | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.432768    | ns             |
| three_circles | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Paired t-test        | 3.22211e-24 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Paired t-test        | 1.09853e-23 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Paired t-test        | 4.09227e-08 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Paired t-test        | 1.27277e-08 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.20541     | ns             |
| three_circles | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Paired t-test        | 1.02972e-17 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 1.63913e-07 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 1.06096e-05 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 9.22009e-06 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 5.9735e-06  | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | ari        | Wilcoxon signed-rank | 0.100397    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | nmi        | Wilcoxon signed-rank | 0.0605652   | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | silhouette | Paired t-test        | 1.05246e-12 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | ari        | Wilcoxon signed-rank | 6.14673e-08 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | nmi        | Wilcoxon signed-rank | 1.82446e-05 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | silhouette | Paired t-test        | 1.6489e-11  | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=10.0)     | ari        | Wilcoxon signed-rank | 8.32602e-07 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=10.0)     | nmi        | Wilcoxon signed-rank | 0.0840655   | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=10.0)     | silhouette | Wilcoxon signed-rank | 1.30385e-08 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | ari        | Wilcoxon signed-rank | 0.317311    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | nmi        | Wilcoxon signed-rank | 0.317311    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | silhouette | Wilcoxon signed-rank | 0.317311    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Paired t-test        | 0.374203    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Paired t-test        | 0.249866    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 1.30385e-08 | ***            |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Wilcoxon signed-rank | 0.164184    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.026229    | *              |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.0803274   | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.220647    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.640825    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Paired t-test        | 0.554408    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.252744    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.125304    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.597808    | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | ari        | Paired t-test        | 1.20383e-13 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | nmi        | Paired t-test        | 5.07052e-13 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | silhouette | Wilcoxon signed-rank | 0.700033    | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | ari        | Paired t-test        | 1.25226e-11 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | nmi        | Paired t-test        | 1.33527e-05 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | nmi        | Wilcoxon signed-rank | 7.99447e-06 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | silhouette | Paired t-test        | 4.21995e-16 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=10.0)  | ari        | Paired t-test        | 0.76146     | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=10.0)  | nmi        | Paired t-test        | 0.607693    | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=10.0)  | silhouette | Paired t-test        | 0.0256435   | *              |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | ari        | Paired t-test        | 0.927575    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | nmi        | Paired t-test        | 0.019634    | *              |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs k_means (g=1.0)            | silhouette | Paired t-test        | 3.73734e-09 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | ari        | Paired t-test        | 0.00569983  | **             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | nmi        | Paired t-test        | 0.993029    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=1.0)       | silhouette | Paired t-test        | 0.0117918   | *              |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=10.0)    | ari        | Paired t-test        | 2.12979e-13 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=10.0)    | nmi        | Paired t-test        | 1.78225e-09 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=10.0)    | silhouette | Paired t-test        | 0.853119    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 0.253436    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.62866     | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.0980642   | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs k_means (g=1.0)            | ari        | Paired t-test        | 0.692829    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs k_means (g=1.0)            | nmi        | Wilcoxon signed-rank | 0.611351    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs k_means (g=1.0)            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_knn (g=1.0)       | ari        | Paired t-test        | 0.397553    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_knn (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.935399    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_knn (g=1.0)       | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs ukml_classical (g=0.01)    | ari        | Paired t-test        | 5.8086e-11  | ***            |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs ukml_classical (g=0.01)    | nmi        | Paired t-test        | 0.00142127  | **             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs ukml_classical (g=0.01)    | silhouette | Paired t-test        | 0.00138442  | **             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs quantum_euclidean (g=0.01) | ari        | Identical            | 1           | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs quantum_euclidean (g=0.01) | nmi        | Identical            | 1           | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs quantum_euclidean (g=0.01) | silhouette | Identical            | 1           | ns             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | ari        | Wilcoxon signed-rank | 5.14463e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | nmi        | Wilcoxon signed-rank | 3.53903e-08 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs k_means (g=1.0)             | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | ari        | Wilcoxon signed-rank | 8.00937e-08 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | nmi        | Wilcoxon signed-rank | 5.9735e-06  | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=1.0)        | silhouette | Paired t-test        | 0.00206936  | **             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | ari        | Wilcoxon signed-rank | 0.00814298  | **             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | nmi        | Wilcoxon signed-rank | 0.00619499  | **             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | silhouette | Paired t-test        | 1.80983e-27 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | ari        | Wilcoxon signed-rank | 0.0356919   | *              |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | nmi        | Wilcoxon signed-rank | 0.123485    | ns             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | silhouette | Wilcoxon signed-rank | 0.374259    | ns             |