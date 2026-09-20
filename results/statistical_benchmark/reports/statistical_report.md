# Relatório de Validação Estatística & Grade de Gammas (N = 30 Execuções)

## Tabela de Desempenho Médio ± Desvio Padrão (Melhor Configuração de Gamma por Modelo)

|                                              |   ('mean', 'ari') |   ('mean', 'nmi') |   ('mean', 'silhouette') |   ('std', 'ari') |   ('std', 'nmi') |   ('std', 'silhouette') |
|:---------------------------------------------|------------------:|------------------:|-------------------------:|-----------------:|-----------------:|------------------------:|
| ('blobs', 'dbscan', 0.25)                    |       0.75788     |        0.811681   |               0.619611   |      0.255693    |      0.205682    |             0.170623    |
| ('blobs', 'kernel_kmeans', 1.0)              |       0.891642    |        0.896476   |               0.672823   |      0.175826    |      0.157437    |             0.128873    |
| ('blobs', 'quantum_euclidean', 10.0)         |       0.88918     |        0.895685   |               0.67208    |      0.18504     |      0.161238    |             0.12844     |
| ('blobs', 'spectral_knn', 5.0)               |       0.835313    |        0.865997   |               0.648096   |      0.218677    |      0.170435    |             0.151108    |
| ('blobs', 'spectral_rbf', 10.0)              |       0.892357    |        0.89915    |               0.673844   |      0.176167    |      0.154933    |             0.125671    |
| ('blobs', 'ukml_classical', 0.01)            |       0.884556    |        0.903099   |               0.675823   |      0.192476    |      0.149801    |             0.12826     |
| ('blobs', 'uqvl_ka_geodesic', 10.0)          |       0.890458    |        0.895777   |               0.671447   |      0.181764    |      0.160956    |             0.128831    |
| ('breast_cancer', 'dbscan', 0.25)            |       0.502672    |        0.42601    |               0.148476   |      0.134698    |      0.0960893   |             0.120128    |
| ('breast_cancer', 'kernel_kmeans', 1.0)      |       0.560161    |        0.470445   |               0.393093   |      0.10018     |      0.098472    |             0.05972     |
| ('breast_cancer', 'quantum_euclidean', 10.0) |       0.498388    |        0.452122   |               0.409058   |      0.188414    |      0.165878    |             0.0673885   |
| ('breast_cancer', 'spectral_knn', 5.0)       |       0.28658     |        0.349917   |               0.241186   |      0.177216    |      0.125981    |             0.0611438   |
| ('breast_cancer', 'spectral_rbf', 0.1)       |       0.444687    |        0.414158   |               0.421834   |      0.177792    |      0.171861    |             0.0656619   |
| ('breast_cancer', 'ukml_classical', 1.0)     |       0.091626    |        0.121401   |               0.472093   |      0.115191    |      0.114699    |             0.0933336   |
| ('breast_cancer', 'uqvl_ka_geodesic', 10.0)  |       0.517727    |        0.470125   |               0.408304   |      0.152783    |      0.136327    |             0.0632487   |
| ('circles', 'dbscan', 0.35)                  |       0.966667    |        0.966667   |               0.0708614  |      0.182574    |      0.182574    |             0.202266    |
| ('circles', 'kernel_kmeans', 10.0)           |       0.0826594   |        0.201897   |               0.00428556 |      0.0300944   |      0.0336535   |             0.0207519   |
| ('circles', 'quantum_euclidean', 0.01)       |       0.022519    |        0.0259389  |               0.279322   |      0.0525213   |      0.0510091   |             0.0778963   |
| ('circles', 'spectral_knn', 5.0)             |       0.821901    |        0.837476   |               0.1075     |      0.369192    |      0.33729     |             0.064694    |
| ('circles', 'spectral_rbf', 10.0)            |       0.274936    |        0.356874   |               0.254346   |      0.262237    |      0.242356    |             0.0557605   |
| ('circles', 'ukml_classical', 0.01)          |       1           |        1          |               0.107933   |      0           |      0           |             0.00241521  |
| ('circles', 'uqvl_ka_geodesic', 10.0)        |       0.990138    |        0.989017   |               0.10946    |      0.0540143   |      0.0601551   |             0.00943647  |
| ('digits', 'dbscan', 0.5)                    |       0.289008    |        0.557891   |               0.132461   |      0.100886    |      0.0723264   |             0.0872841   |
| ('digits', 'kernel_kmeans', 0.1)             |       0.510177    |        0.669645   |               0.317414   |      0.0605878   |      0.0376981   |             0.0296235   |
| ('digits', 'quantum_euclidean', 10.0)        |       0.481414    |        0.661398   |               0.324251   |      0.0599662   |      0.0375177   |             0.0247964   |
| ('digits', 'spectral_knn', 5.0)              |       0.455832    |        0.666986   |               0.302537   |      0.0543852   |      0.0341029   |             0.0382088   |
| ('digits', 'spectral_rbf', 0.1)              |       0.45181     |        0.646234   |               0.326811   |      0.0525495   |      0.0370533   |             0.0223362   |
| ('digits', 'ukml_classical', 1.0)            |       0.426613    |        0.663032   |               0.30481    |      0.0912012   |      0.0521182   |             0.0583328   |
| ('digits', 'uqvl_ka_geodesic', 10.0)         |       0.483775    |        0.663244   |               0.322956   |      0.0742876   |      0.0469003   |             0.0233878   |
| ('ecoli', 'dbscan', 0.5)                     |       0.3667      |        0.400484   |               0.16035    |      0.142023    |      0.131599    |             0.0924286   |
| ('ecoli', 'kernel_kmeans', 0.1)              |       0.41548     |        0.566777   |               0.177966   |      0.0480048   |      0.038501    |             0.017013    |
| ('ecoli', 'quantum_euclidean', 10.0)         |       0.401892    |        0.575569   |               0.249156   |      0.0397982   |      0.0288382   |             0.0123305   |
| ('ecoli', 'spectral_knn', 5.0)               |       0.411323    |        0.589644   |               0.240547   |      0.0567683   |      0.0356831   |             0.0253569   |
| ('ecoli', 'spectral_rbf', 0.01)              |       0.613335    |        0.60764    |               0.0670173  |      0.0673891   |      0.043513    |             0.0364858   |
| ('ecoli', 'ukml_classical', 10.0)            |       0.642517    |        0.648118   |               0.24475    |      0.100554    |      0.0524665   |             0.0505098   |
| ('ecoli', 'uqvl_ka_geodesic', 10.0)          |       0.414705    |        0.577448   |               0.24307    |      0.0601647   |      0.0342284   |             0.0162487   |
| ('glass', 'dbscan', 0.35)                    |       0.284616    |        0.468263   |               0.273203   |      0.00839514  |      0.0100162   |             0.014463    |
| ('glass', 'kernel_kmeans', 0.1)              |       0.253892    |        0.396927   |               0.438424   |      0.0169245   |      0.0253438   |             0.00890673  |
| ('glass', 'quantum_euclidean', 10.0)         |       0.202444    |        0.349026   |               0.505681   |      0.0171171   |      0.0242658   |             0.0375911   |
| ('glass', 'spectral_knn', 5.0)               |       0.178869    |        0.341611   |               0.14519    |      0.0208963   |      0.0242193   |             0.0561715   |
| ('glass', 'spectral_rbf', 0.1)               |       0.228028    |        0.343811   |               0.452674   |      0.0227516   |      0.0424576   |             0.0102559   |
| ('glass', 'ukml_classical', 0.01)            |       0.0957117   |        0.235432   |               0.153481   |      0.0505053   |      0.0770441   |             0.103678    |
| ('glass', 'uqvl_ka_geodesic', 0.1)           |       0.200949    |        0.345516   |               0.474546   |      0.0251597   |      0.0305874   |             0.0515482   |
| ('ionosphere', 'dbscan', 0.35)               |       0.140108    |        0.181703   |               0.125641   |      0.0792214   |      0.0623507   |             0.0847215   |
| ('ionosphere', 'kernel_kmeans', 1.0)         |       0.112707    |        0.132213   |               0.288675   |      0.0309781   |      0.0247238   |             0.0275617   |
| ('ionosphere', 'quantum_euclidean', 0.01)    |       0.16887     |        0.126555   |               0.319444   |      0.10404     |      0.0664378   |             0.0510937   |
| ('ionosphere', 'spectral_knn', 5.0)          |       0.102009    |        0.102971   |               0.369376   |      0.080232    |      0.0321946   |             0.027484    |
| ('ionosphere', 'spectral_rbf', 0.01)         |       0.155598    |        0.118669   |               0.381274   |      0.0361649   |      0.0288702   |             0.0180301   |
| ('ionosphere', 'ukml_classical', 0.01)       |      -0.0357044   |        0.0771205  |               0.357101   |      0.0322491   |      0.0340921   |             0.0336826   |
| ('ionosphere', 'uqvl_ka_geodesic', 0.01)     |       0.16887     |        0.126555   |               0.319444   |      0.10404     |      0.0664378   |             0.0510937   |
| ('iris', 'dbscan', 1.0)                      |       0.568116    |        0.73368    |               0.630047   |      1.1292e-16  |      2.25841e-16 |             1.1292e-16  |
| ('iris', 'kernel_kmeans', 0.1)               |       0.758338    |        0.785665   |               0.503336   |      1.1292e-16  |      0           |             1.1292e-16  |
| ('iris', 'quantum_euclidean', 10.0)          |       0.733609    |        0.779141   |               0.506375   |      0.0163495   |      0.0177565   |             0.00181864  |
| ('iris', 'spectral_knn', 5.0)                |       0.786164    |        0.780831   |               0.481283   |      2.25841e-16 |      1.1292e-16  |             1.1292e-16  |
| ('iris', 'spectral_rbf', 1.0)                |       0.744526    |        0.777663   |               0.506612   |      2.25841e-16 |      1.85547e-16 |             1.1292e-16  |
| ('iris', 'ukml_classical', 0.01)             |       0.563751    |        0.717464   |               0.485566   |      0           |      2.25841e-16 |             1.1292e-16  |
| ('iris', 'uqvl_ka_geodesic', 10.0)           |       0.75407     |        0.798502   |               0.506293   |      0.0134952   |      0.0162803   |             0.00205543  |
| ('moons', 'dbscan', 0.5)                     |       1           |        1          |               0.386512   |      0           |      0           |             0.00412502  |
| ('moons', 'kernel_kmeans', 1.0)              |       0.561431    |        0.458427   |               0.495965   |      0.0176397   |      0.0165293   |             0.00396282  |
| ('moons', 'quantum_euclidean', 10.0)         |       0.561283    |        0.459951   |               0.493812   |      0.0337985   |      0.0333003   |             0.00581144  |
| ('moons', 'spectral_knn', 5.0)               |       0.211536    |        0.272356   |               0.123976   |      0.331619    |      0.29342     |             0.203673    |
| ('moons', 'spectral_rbf', 10.0)              |       1           |        1          |               0.386512   |      0           |      0           |             0.00412502  |
| ('moons', 'ukml_classical', 0.1)             |       1           |        1          |               0.386512   |      0           |      0           |             0.00412502  |
| ('moons', 'uqvl_ka_geodesic', 10.0)          |       0.963849    |        0.954812   |               0.395348   |      0.0894706   |      0.099664    |             0.0197567   |
| ('parkinsons', 'dbscan', 0.5)                |       0.101844    |        0.0952764  |               0.251169   |      2.82301e-17 |      1.4115e-17  |             5.64601e-17 |
| ('parkinsons', 'kernel_kmeans', 0.1)         |       0.283831    |        0.14758    |               0.368589   |      0.00464289  |      0.00333002  |             0.00144304  |
| ('parkinsons', 'quantum_euclidean', 0.1)     |       0.134002    |        0.0746125  |               0.288397   |      0.128594    |      0.0766842   |             0.0435964   |
| ('parkinsons', 'spectral_knn', 5.0)          |       0.104318    |        0.109244   |               0.214357   |      2.82301e-17 |      2.82301e-17 |             8.46902e-17 |
| ('parkinsons', 'spectral_rbf', 0.1)          |       0.231668    |        0.123737   |               0.339557   |      2.82301e-17 |      0           |             1.1292e-16  |
| ('parkinsons', 'ukml_classical', 0.01)       |       0.0341922   |        0.0192899  |               0.578064   |      1.4115e-17  |      7.05752e-18 |             1.1292e-16  |
| ('parkinsons', 'uqvl_ka_geodesic', 0.1)      |       0.120842    |        0.0693214  |               0.282058   |      0.128866    |      0.0765651   |             0.0387879   |
| ('pinwheel_2d', 'dbscan', 0.15)              |       0.397719    |        0.483821   |               0.034612   |      0.333012    |      0.378676    |             0.593434    |
| ('pinwheel_2d', 'kernel_kmeans', 10.0)       |       0.747278    |        0.774189   |               0.50999    |      0.172216    |      0.137245    |             0.104184    |
| ('pinwheel_2d', 'quantum_euclidean', 10.0)   |       0.931098    |        0.921542   |               0.581586   |      0.0732479   |      0.0732801   |             0.00902872  |
| ('pinwheel_2d', 'spectral_knn', 5.0)         |       0.536048    |        0.639847   |               0.329984   |      0.286706    |      0.233204    |             0.212902    |
| ('pinwheel_2d', 'spectral_rbf', 0.1)         |       0.986368    |        0.979169   |               0.587411   |      0.0127719   |      0.0193682   |             0.00325948  |
| ('pinwheel_2d', 'ukml_classical', 0.01)      |       0.965097    |        0.958059   |               0.584446   |      0.0411439   |      0.0431831   |             0.00677049  |
| ('pinwheel_2d', 'uqvl_ka_geodesic', 10.0)    |       0.813845    |        0.838803   |               0.547632   |      0.19538     |      0.145468    |             0.0524146   |
| ('sonar', 'dbscan', 0.35)                    |       0.0222862   |        0.147305   |              -0.0887909  |      0.00764672  |      0.00533705  |             0.0318347   |
| ('sonar', 'kernel_kmeans', 1.0)              |      -8.74348e-05 |        0.0120432  |               0.092469   |      0.00590551  |      0.0116424   |             0.0153721   |
| ('sonar', 'quantum_euclidean', 0.1)          |       0.0215732   |        0.0229047  |               0.155236   |      0.0290134   |      0.0261627   |             0.0268719   |
| ('sonar', 'spectral_knn', 5.0)               |       0.0163384   |        0.0455857  |               0.159029   |      0.0216478   |      0.038872    |             0.0652542   |
| ('sonar', 'spectral_rbf', 0.01)              |       0.00400935  |        0.00674281 |               0.209501   |      0.00310917  |      0.00222493  |             0.00343702  |
| ('sonar', 'ukml_classical', 10.0)            |      -0.00327942  |        0.0117533  |               0.259297   |      0.00195661  |      0.00785113  |             0.0327596   |
| ('sonar', 'uqvl_ka_geodesic', 0.1)           |       0.0215296   |        0.0228773  |               0.155309   |      0.029048    |      0.0261853   |             0.0268431   |
| ('three_circles', 'dbscan', 0.25)            |       0.670101    |        0.747319   |               0.128629   |      0.225882    |      0.15023     |             0.0532839   |
| ('three_circles', 'kernel_kmeans', 1.0)      |       0.47234     |        0.533236   |               0.209888   |      0.0112649   |      0.0183688   |             0.0076186   |
| ('three_circles', 'quantum_euclidean', 10.0) |       0.291386    |        0.335877   |               0.278871   |      0.112578    |      0.124273    |             0.0299623   |
| ('three_circles', 'spectral_knn', 5.0)       |       0.91275     |        0.930266   |               0.0543899  |      0.147153    |      0.114374    |             0.0333048   |
| ('three_circles', 'spectral_rbf', 10.0)      |       0.238626    |        0.327875   |               0.288836   |      0.0530691   |      0.0651406   |             0.0188635   |
| ('three_circles', 'ukml_classical', 0.01)    |       0.873456    |        0.899766   |               0.0621334  |      0.155977    |      0.117679    |             0.0326347   |
| ('three_circles', 'uqvl_ka_geodesic', 10.0)  |       0.398707    |        0.458916   |               0.20173    |      0.0697418   |      0.0817981   |             0.0872005   |
| ('varied', 'dbscan', 0.15)                   |       0.679952    |        0.698224   |               0.434581   |      0.137619    |      0.109385    |             0.137895    |
| ('varied', 'kernel_kmeans', 1.0)             |       0.823709    |        0.845772   |               0.643419   |      0.147074    |      0.115562    |             0.0932397   |
| ('varied', 'quantum_euclidean', 10.0)        |       0.784091    |        0.817005   |               0.657131   |      0.174915    |      0.129653    |             0.0819093   |
| ('varied', 'spectral_knn', 5.0)              |       0.814314    |        0.843649   |               0.627964   |      0.206572    |      0.157917    |             0.11416     |
| ('varied', 'spectral_rbf', 0.1)              |       0.731099    |        0.773628   |               0.643988   |      0.163377    |      0.127068    |             0.0850618   |
| ('varied', 'ukml_classical', 0.1)            |       0.715906    |        0.762657   |               0.592511   |      0.276496    |      0.232078    |             0.175091    |
| ('varied', 'uqvl_ka_geodesic', 10.0)         |       0.790868    |        0.825616   |               0.653088   |      0.17767     |      0.13339     |             0.0829261   |
| ('vehicle', 'dbscan', 0.35)                  |       0.0530195   |        0.155121   |               0.108701   |      0.0400509   |      0.063439    |             0.183846    |
| ('vehicle', 'kernel_kmeans', 0.1)            |       0.109171    |        0.172324   |               0.348393   |      0.0265664   |      0.0274055   |             0.047806    |
| ('vehicle', 'quantum_euclidean', 10.0)       |       0.0993048   |        0.147003   |               0.316211   |      0.0352546   |      0.0380718   |             0.0375252   |
| ('vehicle', 'spectral_knn', 5.0)             |       0.102763    |        0.160232   |               0.285437   |      0.0330535   |      0.0430491   |             0.0564685   |
| ('vehicle', 'spectral_rbf', 0.1)             |       0.0853246   |        0.13252    |               0.317304   |      0.045092    |      0.0517229   |             0.0385355   |
| ('vehicle', 'ukml_classical', 0.01)          |       0.0934992   |        0.147786   |               0.317502   |      0.0315875   |      0.0311608   |             0.0398543   |
| ('vehicle', 'uqvl_ka_geodesic', 10.0)        |       0.103652    |        0.153279   |               0.314304   |      0.0326986   |      0.0369477   |             0.0395934   |
| ('wine', 'dbscan', 0.35)                     |       0.199364    |        0.380986   |              -0.108488   |      5.64601e-17 |      5.64601e-17 |             4.23451e-17 |
| ('wine', 'kernel_kmeans', 1.0)               |       0.444284    |        0.440342   |               0.277327   |      0.00264834  |      0.00237594  |             0.00300306  |
| ('wine', 'quantum_euclidean', 10.0)          |       0.56146     |        0.614695   |               0.319453   |      0.0280757   |      0.0305635   |             0.00257549  |
| ('wine', 'spectral_knn', 5.0)                |       0.456077    |        0.556183   |               0.308715   |      0.00198835  |      0.0013431   |             0.000590017 |
| ('wine', 'spectral_rbf', 0.1)                |       0.646359    |        0.608725   |               0.310209   |      0           |      1.59693e-16 |             0           |
| ('wine', 'ukml_classical', 0.1)              |       0.541678    |        0.612764   |               0.322042   |      2.25841e-16 |      1.93398e-16 |             0           |
| ('wine', 'uqvl_ka_geodesic', 10.0)           |       0.558451    |        0.603686   |               0.320308   |      0.0306022   |      0.0319251   |             0.0022126   |

## Testes de Significância Estatística (p-valores entre as Melhores Configurações)

| dataset       | comparison                                              | metric     | test_name            |     p_value | significance   |
|:--------------|:--------------------------------------------------------|:-----------|:---------------------|------------:|:---------------|
| moons         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | ari        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | nmi        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | silhouette | Wilcoxon signed-rank | 0.0117187   | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 1.7246e-06  | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 1.7246e-06  | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | ari        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | nmi        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | silhouette | Wilcoxon signed-rank | 0.0117187   | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | ari        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | nmi        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | silhouette | Wilcoxon signed-rank | 0.0117187   | *              |
| moons         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | ari        | Wilcoxon signed-rank | 1.70837e-06 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | nmi        | Wilcoxon signed-rank | 1.70837e-06 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Wilcoxon signed-rank | 3.15263e-06 | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Wilcoxon signed-rank | 2.9891e-06  | ***            |
| moons         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Paired t-test        | 5.99821e-08 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=0.01) | ari        | Wilcoxon signed-rank | 1.73222e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=0.01) | nmi        | Wilcoxon signed-rank | 1.73222e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=0.01) | silhouette | Wilcoxon signed-rank | 3.72529e-09 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | ari        | Wilcoxon signed-rank | 5.44257e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | nmi        | Wilcoxon signed-rank | 5.44257e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | silhouette | Wilcoxon signed-rank | 5.60612e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | ari        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | nmi        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | silhouette | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=10.0)     | ari        | Wilcoxon signed-rank | 1.70407e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=10.0)     | nmi        | Wilcoxon signed-rank | 1.70407e-06 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=10.0)     | silhouette | Paired t-test        | 2.55033e-21 | ***            |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Wilcoxon signed-rank | 0.0277078   | *              |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Wilcoxon signed-rank | 0.0277078   | *              |
| circles       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Wilcoxon signed-rank | 0.00152516  | **             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.000664738 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.000602179 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 0.0010053   | **             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.00648865  | **             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.0138122   | *              |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.00720909  | **             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | ari        | Wilcoxon signed-rank | 3.03585e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | nmi        | Wilcoxon signed-rank | 3.03585e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | silhouette | Wilcoxon signed-rank | 1.09972e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.15)            | ari        | Paired t-test        | 3.63249e-07 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.15)            | nmi        | Wilcoxon signed-rank | 4.14721e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.15)            | silhouette | Wilcoxon signed-rank | 4.22841e-06 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=10.0)     | ari        | Paired t-test        | 0.216146    | ns             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=10.0)     | nmi        | Paired t-test        | 0.115661    | ns             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=10.0)     | silhouette | Wilcoxon signed-rank | 0.335933    | ns             |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Paired t-test        | 1.16814e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 5.67418e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Wilcoxon signed-rank | 1.67018e-05 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | ari        | Wilcoxon signed-rank | 0.101373    | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | nmi        | Wilcoxon signed-rank | 0.0388073   | *              |
| varied        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | silhouette | Wilcoxon signed-rank | 0.0305989   | *              |
| varied        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 0.217207    | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 0.0619159   | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.0370045   | *              |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | ari        | Wilcoxon signed-rank | 8.14477e-05 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | nmi        | Wilcoxon signed-rank | 4.90255e-05 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | silhouette | Paired t-test        | 0.110956    | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.15)            | ari        | Paired t-test        | 2.62937e-06 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.15)            | nmi        | Paired t-test        | 4.90175e-10 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.15)            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | ari        | Wilcoxon signed-rank | 0.000239757 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | nmi        | Wilcoxon signed-rank | 0.000544819 | ***            |
| varied        | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | silhouette | Wilcoxon signed-rank | 0.142532    | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Wilcoxon signed-rank | 0.152836    | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 0.0929783   | ns             |
| varied        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Wilcoxon signed-rank | 0.000355039 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 1.39955e-06 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 1.99571e-06 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.000108109 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.750047    | ns             |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=1.0)       | ari        | Wilcoxon signed-rank | 0.000551141 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=1.0)       | nmi        | Wilcoxon signed-rank | 4.24465e-05 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=1.0)       | silhouette | Wilcoxon signed-rank | 0.020833    | *              |
| iris          | uqvl_ka_geodesic (g=10.0) vs dbscan (g=1.0)             | ari        | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs dbscan (g=1.0)             | nmi        | Wilcoxon signed-rank | 1.39955e-06 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs dbscan (g=1.0)             | silhouette | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | ari        | Wilcoxon signed-rank | 0.660566    | ns             |
| iris          | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | nmi        | Wilcoxon signed-rank | 0.000684244 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | silhouette | Wilcoxon signed-rank | 2.18651e-05 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Wilcoxon signed-rank | 7.84817e-07 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Wilcoxon signed-rank | 7.70344e-05 | ***            |
| iris          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | ari        | Paired t-test        | 0.00547109  | **             |
| wine          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | nmi        | Paired t-test        | 0.130202    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.1)     | silhouette | Paired t-test        | 0.000179696 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.633877    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 0.301569    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.127525    | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | ari        | Paired t-test        | 9.73598e-16 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | nmi        | Paired t-test        | 0.39444     | ns             |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | silhouette | Paired t-test        | 3.59823e-21 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | ari        | Paired t-test        | 7.88716e-33 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | nmi        | Paired t-test        | 2.34182e-26 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | silhouette | Paired t-test        | 4.17174e-68 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | ari        | Paired t-test        | 4.96782e-19 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | nmi        | Paired t-test        | 1.14893e-22 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | silhouette | Wilcoxon signed-rank | 1.73331e-06 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Paired t-test        | 1.78722e-17 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 5.43234e-09 | ***            |
| wine          | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Paired t-test        | 9.88693e-23 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | ari        | Paired t-test        | 5.21793e-14 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | nmi        | Paired t-test        | 3.44404e-12 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | silhouette | Paired t-test        | 0.00179738  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.446912    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.328338    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.381172    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | ari        | Paired t-test        | 0.00493302  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | nmi        | Paired t-test        | 0.00924367  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | silhouette | Paired t-test        | 0.0531977   | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | ari        | Paired t-test        | 0.710317    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | nmi        | Paired t-test        | 0.183696    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | ari        | Paired t-test        | 0.0706858   | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | nmi        | Paired t-test        | 0.984851    | ns             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | silhouette | Wilcoxon signed-rank | 0.00256009  | **             |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Paired t-test        | 7.38334e-07 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 2.76532e-05 | ***            |
| breast_cancer | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Paired t-test        | 5.67748e-13 | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | ari        | Paired t-test        | 0.000569716 | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | nmi        | Paired t-test        | 0.9803      | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=1.0)     | silhouette | Wilcoxon signed-rank | 0.289366    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.779007    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 0.280087    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.702245    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | ari        | Paired t-test        | 0.00248142  | **             |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | nmi        | Paired t-test        | 0.0135268   | *              |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | silhouette | Paired t-test        | 0.269512    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | ari        | Paired t-test        | 6.855e-13   | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | nmi        | Paired t-test        | 2.67155e-09 | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | silhouette | Paired t-test        | 8.8731e-14  | ***            |
| digits        | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | ari        | Paired t-test        | 0.0112474   | *              |
| digits        | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | nmi        | Paired t-test        | 0.315863    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | silhouette | Paired t-test        | 0.113166    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Paired t-test        | 0.0416908   | *              |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 0.535668    | ns             |
| digits        | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Wilcoxon signed-rank | 0.00711146  | **             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.396726    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.140146    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 0.271948    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 0.530285    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 1           | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.432768    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | ari        | Wilcoxon signed-rank | 0.58292     | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | nmi        | Wilcoxon signed-rank | 0.0994809   | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | silhouette | Wilcoxon signed-rank | 0.00603956  | **             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | ari        | Wilcoxon signed-rank | 9.93812e-06 | ***            |
| blobs         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | nmi        | Wilcoxon signed-rank | 0.00180672  | **             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | silhouette | Paired t-test        | 0.0651392   | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | ari        | Wilcoxon signed-rank | 0.593618    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | nmi        | Wilcoxon signed-rank | 0.550924    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | silhouette | Wilcoxon signed-rank | 0.0258429   | *              |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Wilcoxon signed-rank | 0.0356007   | *              |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Wilcoxon signed-rank | 0.305874    | ns             |
| blobs         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Wilcoxon signed-rank | 0.53213     | ns             |
| three_circles | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Paired t-test        | 1.02972e-17 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Wilcoxon signed-rank | 1.63913e-07 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 1.06096e-05 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Wilcoxon signed-rank | 9.22009e-06 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 5.9735e-06  | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | ari        | Paired t-test        | 8.18842e-13 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | nmi        | Paired t-test        | 4.13714e-08 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=10.0)      | silhouette | Wilcoxon signed-rank | 1.02445e-07 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | ari        | Wilcoxon signed-rank | 8.32602e-07 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | nmi        | Paired t-test        | 2.54503e-11 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.25)            | silhouette | Paired t-test        | 0.000352908 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | ari        | Paired t-test        | 4.12218e-06 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | nmi        | Paired t-test        | 5.78012e-05 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=1.0)      | silhouette | Wilcoxon signed-rank | 0.597808    | ns             |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 5.1207e-22  | ***            |
| three_circles | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Wilcoxon signed-rank | 5.71832e-07 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=10.0)     | ari        | Wilcoxon signed-rank | 8.32602e-07 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=10.0)     | nmi        | Wilcoxon signed-rank | 0.0840655   | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=10.0)     | silhouette | Wilcoxon signed-rank | 1.30385e-08 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | ari        | Wilcoxon signed-rank | 0.317311    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | nmi        | Wilcoxon signed-rank | 0.317311    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | silhouette | Wilcoxon signed-rank | 0.317311    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.01)       | ari        | Wilcoxon signed-rank | 0.0208499   | *              |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.01)       | nmi        | Wilcoxon signed-rank | 0.0105983   | *              |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.01)       | silhouette | Paired t-test        | 1.39925e-11 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.35)             | ari        | Wilcoxon signed-rank | 0.338742    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.35)             | nmi        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.35)             | silhouette | Paired t-test        | 5.08987e-27 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=1.0)       | ari        | Wilcoxon signed-rank | 0.000666553 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=1.0)       | nmi        | Wilcoxon signed-rank | 0.151887    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=1.0)       | silhouette | Paired t-test        | 3.32541e-12 | ***            |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | ari        | Paired t-test        | 0.482634    | ns             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | nmi        | Paired t-test        | 0.0063822   | **             |
| sonar         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | silhouette | Paired t-test        | 0.779837    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | ari        | Wilcoxon signed-rank | 0.220647    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | nmi        | Wilcoxon signed-rank | 0.640825    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=0.01)    | silhouette | Paired t-test        | 0.554408    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Paired t-test        | 0.252744    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.125304    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Wilcoxon signed-rank | 0.597808    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | ari        | Paired t-test        | 0.00646156  | **             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | nmi        | Paired t-test        | 0.00621265  | **             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.1)       | silhouette | Paired t-test        | 0.527352    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | ari        | Paired t-test        | 9.15715e-07 | ***            |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | nmi        | Paired t-test        | 0.889466    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.35)            | silhouette | Wilcoxon signed-rank | 1.68383e-06 | ***            |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | ari        | Wilcoxon signed-rank | 0.20541     | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | nmi        | Paired t-test        | 0.0097895   | **             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | silhouette | Wilcoxon signed-rank | 1.30385e-07 | ***            |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Paired t-test        | 0.882875    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 0.320959    | ns             |
| vehicle       | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Paired t-test        | 0.000771501 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | nmi        | Wilcoxon signed-rank | 7.99447e-06 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | silhouette | Paired t-test        | 4.21995e-16 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=10.0)  | ari        | Paired t-test        | 0.76146     | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=10.0)  | nmi        | Paired t-test        | 0.607693    | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=10.0)  | silhouette | Paired t-test        | 0.0256435   | *              |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.1)        | ari        | Paired t-test        | 9.60172e-06 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.1)        | nmi        | Paired t-test        | 0.833269    | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.1)        | silhouette | Paired t-test        | 0.0326904   | *              |
| glass         | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.35)             | ari        | Paired t-test        | 1.05128e-18 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.35)             | nmi        | Paired t-test        | 1.12018e-19 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.35)             | silhouette | Paired t-test        | 1.31725e-19 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=0.1)       | ari        | Paired t-test        | 3.53696e-12 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=0.1)       | nmi        | Wilcoxon signed-rank | 8.32602e-07 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=0.1)       | silhouette | Paired t-test        | 0.000766841 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | ari        | Paired t-test        | 0.000581265 | ***            |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | nmi        | Paired t-test        | 0.585884    | ns             |
| glass         | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | silhouette | Paired t-test        | 8.9764e-20  | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=10.0)    | ari        | Paired t-test        | 2.12979e-13 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=10.0)    | nmi        | Paired t-test        | 1.78225e-09 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs ukml_classical (g=10.0)    | silhouette | Paired t-test        | 0.853119    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | ari        | Wilcoxon signed-rank | 0.253436    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | nmi        | Paired t-test        | 0.62866     | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs quantum_euclidean (g=10.0) | silhouette | Paired t-test        | 0.0980642   | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.01)      | ari        | Paired t-test        | 2.91234e-17 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.01)      | nmi        | Paired t-test        | 0.000138436 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_rbf (g=0.01)      | silhouette | Paired t-test        | 4.3377e-20  | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | ari        | Wilcoxon signed-rank | 0.308521    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | nmi        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs dbscan (g=0.5)             | silhouette | Wilcoxon signed-rank | 1.06096e-05 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | ari        | Paired t-test        | 0.934605    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | nmi        | Paired t-test        | 0.0295408   | *              |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs kernel_kmeans (g=0.1)      | silhouette | Paired t-test        | 1.89663e-15 | ***            |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | ari        | Paired t-test        | 0.793414    | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | nmi        | Paired t-test        | 0.0813783   | ns             |
| ecoli         | uqvl_ka_geodesic (g=10.0) vs spectral_knn (g=5.0)       | silhouette | Paired t-test        | 0.645317    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs ukml_classical (g=0.01)    | ari        | Paired t-test        | 5.8086e-11  | ***            |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs ukml_classical (g=0.01)    | nmi        | Paired t-test        | 0.00142127  | **             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs ukml_classical (g=0.01)    | silhouette | Paired t-test        | 0.00138442  | **             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs quantum_euclidean (g=0.01) | ari        | Identical            | 1           | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs quantum_euclidean (g=0.01) | nmi        | Identical            | 1           | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs quantum_euclidean (g=0.01) | silhouette | Identical            | 1           | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_rbf (g=0.01)      | ari        | Paired t-test        | 0.490026    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_rbf (g=0.01)      | nmi        | Wilcoxon signed-rank | 0.991374    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_rbf (g=0.01)      | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs dbscan (g=0.35)            | ari        | Paired t-test        | 0.237266    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs dbscan (g=0.35)            | nmi        | Paired t-test        | 0.00515552  | **             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs dbscan (g=0.35)            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs kernel_kmeans (g=1.0)      | ari        | Paired t-test        | 0.00331251  | **             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs kernel_kmeans (g=1.0)      | nmi        | Wilcoxon signed-rank | 0.253436    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs kernel_kmeans (g=1.0)      | silhouette | Wilcoxon signed-rank | 0.000666553 | ***            |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_knn (g=5.0)       | ari        | Paired t-test        | 0.0135957   | *              |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_knn (g=5.0)       | nmi        | Wilcoxon signed-rank | 0.212933    | ns             |
| ionosphere    | uqvl_ka_geodesic (g=0.01) vs spectral_knn (g=5.0)       | silhouette | Paired t-test        | 6.47816e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | ari        | Wilcoxon signed-rank | 0.00814298  | **             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | nmi        | Wilcoxon signed-rank | 0.00619499  | **             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs ukml_classical (g=0.01)     | silhouette | Paired t-test        | 1.80983e-27 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | ari        | Wilcoxon signed-rank | 0.0356919   | *              |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | nmi        | Wilcoxon signed-rank | 0.123485    | ns             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs quantum_euclidean (g=0.1)   | silhouette | Wilcoxon signed-rank | 0.374259    | ns             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.1)        | ari        | Wilcoxon signed-rank | 0.000152871 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.1)        | nmi        | Wilcoxon signed-rank | 0.00087182  | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_rbf (g=0.1)        | silhouette | Paired t-test        | 5.92894e-09 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.5)              | ari        | Wilcoxon signed-rank | 0.489846    | ns             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.5)              | nmi        | Wilcoxon signed-rank | 0.0522633   | ns             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs dbscan (g=0.5)              | silhouette | Paired t-test        | 0.000148683 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=0.1)       | ari        | Wilcoxon signed-rank | 1.68383e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=0.1)       | nmi        | Wilcoxon signed-rank | 2.07983e-05 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs kernel_kmeans (g=0.1)       | silhouette | Paired t-test        | 5.93327e-13 | ***            |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | ari        | Wilcoxon signed-rank | 0.542528    | ns             |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | nmi        | Wilcoxon signed-rank | 0.0196608   | *              |
| parkinsons    | uqvl_ka_geodesic (g=0.1) vs spectral_knn (g=5.0)        | silhouette | Paired t-test        | 1.81357e-10 | ***            |