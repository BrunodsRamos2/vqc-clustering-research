# Relatório Estatístico Não-Supervisionado Estrito (N = 30 Execuções)

Critérios: UQVL-KA e VQC-Euc com gamma=10.0 fixo a priori; Kernel-KM e Spec-RBF com Heurística da Mediana; DBSCAN com Método do Cotovelo; Spec-KNN com k=5.

## Desempenho Médio ± Desvio Padrão

|                                                        |   ('mean', 'ari') |   ('mean', 'nmi') |   ('mean', 'silhouette') |   ('std', 'ari') |   ('std', 'nmi') |   ('std', 'silhouette') |
|:-------------------------------------------------------|------------------:|------------------:|-------------------------:|-----------------:|-----------------:|------------------------:|
| ('blobs', 'dbscan', 0.1561982989591527)                |        0.730942   |       0.763178    |                0.543132  |      0.226565    |      0.180423    |             0.134905    |
| ('blobs', 'kernel_kmeans', 0.13011572550596)           |        0.892429   |       0.896745    |                0.67248   |      0.176112    |      0.158016    |             0.128993    |
| ('blobs', 'quantum_euclidean', 10.0)                   |        0.88918    |       0.895685    |                0.67208   |      0.18504     |      0.161238    |             0.12844     |
| ('blobs', 'spectral_knn', 5.0)                         |        0.835313   |       0.865997    |                0.648096  |      0.218677    |      0.170435    |             0.151108    |
| ('blobs', 'spectral_rbf', 0.13011572550596)            |        0.882454   |       0.884615    |                0.671994  |      0.177739    |      0.16304     |             0.12715     |
| ('blobs', 'ukml_classical', 10.0)                      |        0.872195   |       0.895694    |                0.670672  |      0.198456    |      0.150411    |             0.133873    |
| ('blobs', 'uqvl_ka_geodesic', 10.0)                    |        0.890458   |       0.895777    |                0.671447  |      0.181764    |      0.160956    |             0.128831    |
| ('breast_cancer', 'dbscan', 0.8943035241766824)        |        0.114568   |       0.159832    |                0.535996  |      0.0512097   |      0.0475834   |             0.075809    |
| ('breast_cancer', 'kernel_kmeans', 0.3323962085319209) |        0.498811   |       0.429912    |                0.422439  |      0.113887    |      0.108449    |             0.0398261   |
| ('breast_cancer', 'quantum_euclidean', 10.0)           |        0.498388   |       0.452122    |                0.409058  |      0.188414    |      0.165878    |             0.0673885   |
| ('breast_cancer', 'spectral_knn', 5.0)                 |        0.28658    |       0.349917    |                0.241186  |      0.177216    |      0.125981    |             0.0611438   |
| ('breast_cancer', 'spectral_rbf', 0.3323962085319209)  |        0.0993696  |       0.116114    |                0.58811   |      0.12328     |      0.121153    |             0.141931    |
| ('breast_cancer', 'ukml_classical', 10.0)              |        0.0768043  |       0.104252    |                0.470248  |      0.106911    |      0.10242     |             0.100775    |
| ('breast_cancer', 'uqvl_ka_geodesic', 10.0)            |        0.517727   |       0.470125    |                0.408304  |      0.152783    |      0.136327    |             0.0632487   |
| ('circles', 'dbscan', 0.2807848642185396)              |        0.76177    |       0.780944    |                0.117681  |      0.148502    |      0.141771    |             0.0453358   |
| ('circles', 'kernel_kmeans', 0.2345340782106542)       |       -0.00467184 |       0.00026997  |                0.355345  |      0.000590473 |      0.00042333  |             0.00431356  |
| ('circles', 'quantum_euclidean', 10.0)                 |       -0.00375198 |       0.000923878 |                0.34836   |      0.00204206  |      0.00147456  |             0.00688152  |
| ('circles', 'spectral_knn', 5.0)                       |        0.821901   |       0.837476    |                0.1075    |      0.369192    |      0.33729     |             0.064694    |
| ('circles', 'spectral_rbf', 0.2345340782106542)        |       -0.00467695 |       0.000265538 |                0.353958  |      0.000537762 |      0.000384696 |             0.00458731  |
| ('circles', 'ukml_classical', 10.0)                    |        1          |       1           |                0.107933  |      0           |      0           |             0.00241521  |
| ('circles', 'uqvl_ka_geodesic', 10.0)                  |        0.990138   |       0.989017    |                0.10946   |      0.0540143   |      0.0601551   |             0.00943647  |
| ('digits', 'dbscan', 0.8082356276812002)               |        0.0331195  |       0.149032    |                0.0268131 |      0.0567418   |      0.172565    |             0.204775    |
| ('digits', 'kernel_kmeans', 0.1400309521093406)        |        0.514021   |       0.670082    |                0.319812  |      0.0597348   |      0.0392835   |             0.0267171   |
| ('digits', 'quantum_euclidean', 10.0)                  |        0.481414   |       0.661398    |                0.324251  |      0.0599662   |      0.0375177   |             0.0247964   |
| ('digits', 'spectral_knn', 5.0)                        |        0.455832   |       0.666986    |                0.302537  |      0.0543852   |      0.0341029   |             0.0382088   |
| ('digits', 'spectral_rbf', 0.1400309521093406)         |        0.458109   |       0.651723    |                0.328891  |      0.0557592   |      0.0396422   |             0.0221118   |
| ('digits', 'ukml_classical', 10.0)                     |        0.405375   |       0.652944    |                0.281847  |      0.0820774   |      0.0525716   |             0.056558    |
| ('digits', 'uqvl_ka_geodesic', 10.0)                   |        0.483775   |       0.663244    |                0.322956  |      0.0742876   |      0.0469003   |             0.0233878   |
| ('ecoli', 'dbscan', 0.6268730345423668)                |        0.0177383  |       0.0508802   |                0.26373   |      0.0297745   |      0.0629091   |             0.0564426   |
| ('ecoli', 'kernel_kmeans', 0.1707227283932756)         |        0.410244   |       0.566223    |                0.179378  |      0.0500066   |      0.0391288   |             0.0190162   |
| ('ecoli', 'quantum_euclidean', 10.0)                   |        0.401892   |       0.575569    |                0.249156  |      0.0397982   |      0.0288382   |             0.0123305   |
| ('ecoli', 'spectral_knn', 5.0)                         |        0.411323   |       0.589644    |                0.240547  |      0.0567683   |      0.0356831   |             0.0253569   |
| ('ecoli', 'spectral_rbf', 0.1707227283932756)          |        0.385968   |       0.555256    |                0.249011  |      0.088498    |      0.0459004   |             0.0228479   |
| ('ecoli', 'ukml_classical', 10.0)                      |        0.642517   |       0.648118    |                0.24475   |      0.100554    |      0.0524665   |             0.0505098   |
| ('ecoli', 'uqvl_ka_geodesic', 10.0)                    |        0.414705   |       0.577448    |                0.24307   |      0.0601647   |      0.0342284   |             0.0162487   |
| ('glass', 'dbscan', 0.3562402610226191)                |        0.269311   |       0.441739    |                0.286598  |      0.0456697   |      0.0734608   |             0.0552534   |
| ('glass', 'kernel_kmeans', 0.5401292405935406)         |        0.211894   |       0.342849    |                0.300921  |      0.026476    |      0.0087716   |             0.0466851   |
| ('glass', 'quantum_euclidean', 10.0)                   |        0.202444   |       0.349026    |                0.505681  |      0.0171171   |      0.0242658   |             0.0375911   |
| ('glass', 'spectral_knn', 5.0)                         |        0.178869   |       0.341611    |                0.14519   |      0.0208963   |      0.0242193   |             0.0561715   |
| ('glass', 'spectral_rbf', 0.5401292405935406)          |        0.206798   |       0.362041    |                0.538688  |      0.0352452   |      0.0456227   |             0.028304    |
| ('glass', 'ukml_classical', 10.0)                      |        0.0528578  |       0.169871    |                0.34569   |      0.01469     |      0.0259203   |             0.0953709   |
| ('glass', 'uqvl_ka_geodesic', 10.0)                    |        0.199197   |       0.344076    |                0.478265  |      0.0217161   |      0.0270538   |             0.0592301   |
| ('ionosphere', 'dbscan', 0.6335512398188236)           |        0.0568477  |       0.12279     |                0.24263   |      0.0436234   |      0.0353798   |             0.0687285   |
| ('ionosphere', 'kernel_kmeans', 0.1818138717798679)    |        0.130474   |       0.0944403   |                0.368738  |      0.0403427   |      0.0322495   |             0.022253    |
| ('ionosphere', 'quantum_euclidean', 10.0)              |        0.147556   |       0.112529    |                0.380878  |      0.0464497   |      0.0354864   |             0.0180341   |
| ('ionosphere', 'spectral_knn', 5.0)                    |        0.102009   |       0.102971    |                0.369376  |      0.080232    |      0.0321946   |             0.027484    |
| ('ionosphere', 'spectral_rbf', 0.1818138717798679)     |        0.149618   |       0.110859    |                0.382256  |      0.0381016   |      0.0321343   |             0.0178875   |
| ('ionosphere', 'ukml_classical', 10.0)                 |       -0.0425845  |       0.0658195   |                0.354675  |      0.0135406   |      0.0236206   |             0.0326309   |
| ('ionosphere', 'uqvl_ka_geodesic', 10.0)               |        0.130107   |       0.112377    |                0.381861  |      0.0774491   |      0.036076    |             0.0179208   |
| ('iris', 'dbscan', 0.5697257481746975)                 |        0.550317   |       0.685822    |                0.516957  |      1.1292e-16  |      1.1292e-16  |             1.1292e-16  |
| ('iris', 'kernel_kmeans', 0.1302371706626384)          |        0.743964   |       0.769911    |                0.50381   |      0.000404571 |      0.00557501  |             0.00201529  |
| ('iris', 'quantum_euclidean', 10.0)                    |        0.733609   |       0.779141    |                0.506375  |      0.0163495   |      0.0177565   |             0.00181864  |
| ('iris', 'spectral_knn', 5.0)                          |        0.786164   |       0.780831    |                0.481283  |      2.25841e-16 |      1.1292e-16  |             5.64601e-17 |
| ('iris', 'spectral_rbf', 0.1302371706626384)           |        0.668856   |       0.715062    |                0.501336  |      3.38761e-16 |      1.1292e-16  |             0           |
| ('iris', 'ukml_classical', 10.0)                       |        0.563751   |       0.717464    |                0.485566  |      0           |      2.25841e-16 |             1.1292e-16  |
| ('iris', 'uqvl_ka_geodesic', 10.0)                     |        0.75407    |       0.798502    |                0.506293  |      0.0134952   |      0.0162803   |             0.00205543  |
| ('moons', 'dbscan', 0.1857415098300259)                |        0.731873   |       0.760658    |                0.207305  |      0.174813    |      0.126873    |             0.122501    |
| ('moons', 'kernel_kmeans', 0.2016881517504122)         |        0.518073   |       0.418258    |                0.496947  |      0.0192898   |      0.0177277   |             0.00397498  |
| ('moons', 'quantum_euclidean', 10.0)                   |        0.561283   |       0.459951    |                0.493812  |      0.0337985   |      0.0333003   |             0.00581144  |
| ('moons', 'spectral_knn', 5.0)                         |        0.211536   |       0.272356    |                0.123976  |      0.331619    |      0.29342     |             0.203673    |
| ('moons', 'spectral_rbf', 0.2016881517504122)          |        0.514672   |       0.415059    |                0.49684   |      0.0179403   |      0.016404    |             0.00401542  |
| ('moons', 'ukml_classical', 10.0)                      |        1          |       1           |                0.386512  |      0           |      0           |             0.00412502  |
| ('moons', 'uqvl_ka_geodesic', 10.0)                    |        0.963849   |       0.954812    |                0.395348  |      0.0894706   |      0.099664    |             0.0197567   |
| ('parkinsons', 'dbscan', 0.5361609189889648)           |        0.0123051  |       0.0234723   |                0.393927  |      0           |      7.05752e-18 |             1.1292e-16  |
| ('parkinsons', 'kernel_kmeans', 0.2607171004933769)    |        0.216566   |       0.118986    |                0.329843  |      8.46902e-17 |      4.23451e-17 |             1.1292e-16  |
| ('parkinsons', 'quantum_euclidean', 10.0)              |        0.0753266  |       0.05106     |                0.297386  |      0.139841    |      0.0771159   |             0.0211966   |
| ('parkinsons', 'spectral_knn', 5.0)                    |        0.104318   |       0.109244    |                0.214357  |      2.82301e-17 |      2.82301e-17 |             8.46902e-17 |
| ('parkinsons', 'spectral_rbf', 0.2607171004933769)     |        0.0267585  |       0.00951862  |                0.584533  |      3.52876e-18 |      1.76438e-18 |             0           |
| ('parkinsons', 'ukml_classical', 10.0)                 |       -0.0117248  |       0.000852573 |                0.540529  |      3.52876e-18 |      3.30821e-19 |             0           |
| ('parkinsons', 'uqvl_ka_geodesic', 10.0)               |       -0.00841662 |       0.00682829  |                0.296173  |      0.0517332   |      0.0249417   |             0.01227     |
| ('pinwheel_2d', 'dbscan', 0.1224748255320826)          |        0.623056   |       0.71207     |                0.259006  |      0.205586    |      0.181392    |             0.28199     |
| ('pinwheel_2d', 'kernel_kmeans', 0.267509360091988)    |        0.658547   |       0.699637    |                0.555868  |      0.0897957   |      0.070569    |             0.0107833   |
| ('pinwheel_2d', 'quantum_euclidean', 10.0)             |        0.931098   |       0.921542    |                0.581586  |      0.0732479   |      0.0732801   |             0.00902872  |
| ('pinwheel_2d', 'spectral_knn', 5.0)                   |        0.536048   |       0.639847    |                0.329984  |      0.286706    |      0.233204    |             0.212902    |
| ('pinwheel_2d', 'spectral_rbf', 0.267509360091988)     |        0.902427   |       0.896126    |                0.580632  |      0.102273    |      0.0958543   |             0.0102131   |
| ('pinwheel_2d', 'ukml_classical', 10.0)                |        0.964112   |       0.956849    |                0.584339  |      0.0413509   |      0.0431717   |             0.00676933  |
| ('pinwheel_2d', 'uqvl_ka_geodesic', 10.0)              |        0.813845   |       0.838803    |                0.547632  |      0.19538     |      0.145468    |             0.0524146   |
| ('sonar', 'dbscan', 0.790900627580981)                 |        0.00595883 |       0.0537408   |                0.152207  |      0.00697204  |      0.0249421   |             0.0379394   |
| ('sonar', 'kernel_kmeans', 0.1501440860649073)         |       -0.00201246 |       0.00659213  |                0.244456  |      0.00307531  |      0.00469827  |             0.0100752   |
| ('sonar', 'quantum_euclidean', 10.0)                   |        0.00291811 |       0.00680379  |                0.198618  |      0.00983011  |      0.00788753  |             0.0221447   |
| ('sonar', 'spectral_knn', 5.0)                         |        0.0163384  |       0.0455857   |                0.159029  |      0.0216478   |      0.038872    |             0.0652542   |
| ('sonar', 'spectral_rbf', 0.1501440860649073)          |        0.0028607  |       0.00617508  |                0.210842  |      0.0031511   |      0.00241841  |             0.00325385  |
| ('sonar', 'ukml_classical', 10.0)                      |       -0.00327942 |       0.0117533   |                0.259297  |      0.00195661  |      0.00785113  |             0.0327596   |
| ('sonar', 'uqvl_ka_geodesic', 10.0)                    |        0.00638562 |       0.0104734   |                0.195692  |      0.0199682   |      0.0175259   |             0.0279148   |
| ('three_circles', 'dbscan', 0.3095014406307911)        |        0.136827   |       0.162134    |               -0.743406  |      0.256079    |      0.30068     |             0.478341    |
| ('three_circles', 'kernel_kmeans', 0.3302803943092285) |        0.387199   |       0.44411     |                0.254046  |      0.0104408   |      0.00701863  |             0.00758294  |
| ('three_circles', 'quantum_euclidean', 10.0)           |        0.291386   |       0.335877    |                0.278871  |      0.112578    |      0.124273    |             0.0299623   |
| ('three_circles', 'spectral_knn', 5.0)                 |        0.91275    |       0.930266    |                0.0543899 |      0.147153    |      0.114374    |             0.0333048   |
| ('three_circles', 'spectral_rbf', 0.3302803943092285)  |       -0.0096929  |       0.000521073 |                0.303033  |      0.000999585 |      0.000968275 |             0.00334379  |
| ('three_circles', 'ukml_classical', 10.0)              |        0.862238   |       0.898503    |                0.0734967 |      0.190185    |      0.130314    |             0.0638937   |
| ('three_circles', 'uqvl_ka_geodesic', 10.0)            |        0.398707   |       0.458916    |                0.20173   |      0.0697418   |      0.0817981   |             0.0872005   |
| ('varied', 'dbscan', 0.2170958742731395)               |        0.568216   |       0.650418    |                0.488375  |      0.30075     |      0.271569    |             0.206728    |
| ('varied', 'kernel_kmeans', 0.1424135984300049)        |        0.755977   |       0.797568    |                0.651008  |      0.161915    |      0.118048    |             0.0843699   |
| ('varied', 'quantum_euclidean', 10.0)                  |        0.784091   |       0.817005    |                0.657131  |      0.174915    |      0.129653    |             0.0819093   |
| ('varied', 'spectral_knn', 5.0)                        |        0.814314   |       0.843649    |                0.627964  |      0.206572    |      0.157917    |             0.11416     |
| ('varied', 'spectral_rbf', 0.1424135984300049)         |        0.740961   |       0.783773    |                0.650819  |      0.181707    |      0.138104    |             0.0849816   |
| ('varied', 'ukml_classical', 10.0)                     |        0.658271   |       0.71812     |                0.571789  |      0.328737    |      0.287614    |             0.20691     |
| ('varied', 'uqvl_ka_geodesic', 10.0)                   |        0.790868   |       0.825616    |                0.653088  |      0.17767     |      0.13339     |             0.0829261   |
| ('vehicle', 'dbscan', 0.6892559136354429)              |        0.00257493 |       0.0589254   |                0.426203  |      0.00588522  |      0.0216275   |             0.108197    |
| ('vehicle', 'kernel_kmeans', 0.1762526184676832)       |        0.112099   |       0.170995    |                0.343893  |      0.0275571   |      0.0294223   |             0.0435192   |
| ('vehicle', 'quantum_euclidean', 10.0)                 |        0.0993048  |       0.147003    |                0.316211  |      0.0352546   |      0.0380718   |             0.0375252   |
| ('vehicle', 'spectral_knn', 5.0)                       |        0.102763   |       0.160232    |                0.285437  |      0.0330535   |      0.0430491   |             0.0564685   |
| ('vehicle', 'spectral_rbf', 0.1762526184676832)        |        0.101474   |       0.15904     |                0.343589  |      0.0327069   |      0.031452    |             0.0477061   |
| ('vehicle', 'ukml_classical', 10.0)                    |        0.0524528  |       0.135193    |                0.288234  |      0.0460436   |      0.0542078   |             0.0960333   |
| ('vehicle', 'uqvl_ka_geodesic', 10.0)                  |        0.103652   |       0.153279    |                0.314304  |      0.0326986   |      0.0369477   |             0.0395934   |
| ('wine', 'dbscan', 0.7731225477765105)                 |       -0.00606569 |       0.0134278   |                0.306848  |      8.8219e-19  |      5.29314e-18 |             5.64601e-17 |
| ('wine', 'kernel_kmeans', 0.2286487738181114)          |        0.402452   |       0.436834    |                0.302054  |      0.00697361  |      0.00557264  |             0.00461554  |
| ('wine', 'quantum_euclidean', 10.0)                    |        0.56146    |       0.614695    |                0.319453  |      0.0280757   |      0.0305635   |             0.00257549  |
| ('wine', 'spectral_knn', 5.0)                          |        0.456077   |       0.556183    |                0.308715  |      0.00198835  |      0.0013431   |             0.000590017 |
| ('wine', 'spectral_rbf', 0.2286487738181114)           |        0.508776   |       0.587681    |                0.317403  |      0.0135707   |      0.00641829  |             0.00164477  |
| ('wine', 'ukml_classical', 10.0)                       |        0.46582    |       0.514963    |                0.306796  |      1.1292e-16  |      5.04995e-17 |             1.1292e-16  |
| ('wine', 'uqvl_ka_geodesic', 10.0)                     |        0.558451   |       0.603686    |                0.320308  |      0.0306022   |      0.0319251   |             0.0022126   |

## Testes de Hipótese Pareados (vs UQVL-KA)

| dataset       | comparison                            | metric     | test_name            |     p_value | significance   |
|:--------------|:--------------------------------------|:-----------|:---------------------|------------:|:---------------|
| blobs         | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| blobs         | uqvl_ka_geodesic vs dbscan            | nmi        | Paired t-test        | 1.65537e-08 | ***            |
| blobs         | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 2.25256e-05 | ***            |
| blobs         | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 0.509797    | ns             |
| blobs         | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 0.550924    | ns             |
| blobs         | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 0.140146    | ns             |
| blobs         | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 0.530285    | ns             |
| blobs         | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 1           | ns             |
| blobs         | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 0.432768    | ns             |
| blobs         | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 0.0356007   | *              |
| blobs         | uqvl_ka_geodesic vs spectral_knn      | nmi        | Wilcoxon signed-rank | 0.211476    | ns             |
| blobs         | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 0.53213     | ns             |
| blobs         | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 0.125153    | ns             |
| blobs         | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 0.0145966   | *              |
| blobs         | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 0.795987    | ns             |
| blobs         | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 0.177114    | ns             |
| blobs         | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 0.637767    | ns             |
| blobs         | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 0.826091    | ns             |
| breast_cancer | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 2.72522e-15 | ***            |
| breast_cancer | uqvl_ka_geodesic vs dbscan            | nmi        | Paired t-test        | 9.85758e-14 | ***            |
| breast_cancer | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 1.01495e-08 | ***            |
| breast_cancer | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Paired t-test        | 0.373406    | ns             |
| breast_cancer | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 0.017527    | *              |
| breast_cancer | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Paired t-test        | 0.0527659   | ns             |
| breast_cancer | uqvl_ka_geodesic vs quantum_euclidean | ari        | Paired t-test        | 0.446912    | ns             |
| breast_cancer | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Paired t-test        | 0.328338    | ns             |
| breast_cancer | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 0.381172    | ns             |
| breast_cancer | uqvl_ka_geodesic vs spectral_knn      | ari        | Paired t-test        | 7.38334e-07 | ***            |
| breast_cancer | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 2.76532e-05 | ***            |
| breast_cancer | uqvl_ka_geodesic vs spectral_knn      | silhouette | Paired t-test        | 5.67748e-13 | ***            |
| breast_cancer | uqvl_ka_geodesic vs spectral_rbf      | ari        | Paired t-test        | 5.63482e-12 | ***            |
| breast_cancer | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 1.31413e-11 | ***            |
| breast_cancer | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Paired t-test        | 8.41169e-09 | ***            |
| breast_cancer | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| breast_cancer | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 1.30385e-08 | ***            |
| breast_cancer | uqvl_ka_geodesic vs ukml_classical    | silhouette | Paired t-test        | 0.00621509  | **             |
| circles       | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 3.08839e-05 | ***            |
| circles       | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 3.08839e-05 | ***            |
| circles       | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 0.310384    | ns             |
| circles       | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 1.6364e-06  | ***            |
| circles       | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 1.62087e-06 | ***            |
| circles       | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| circles       | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 1.72351e-06 | ***            |
| circles       | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 1.71269e-06 | ***            |
| circles       | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| circles       | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 0.0277078   | *              |
| circles       | uqvl_ka_geodesic vs spectral_knn      | nmi        | Wilcoxon signed-rank | 0.0277078   | *              |
| circles       | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 0.916512    | ns             |
| circles       | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 1.65835e-06 | ***            |
| circles       | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 1.6416e-06  | ***            |
| circles       | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| circles       | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 0.317311    | ns             |
| circles       | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 0.317311    | ns             |
| digits        | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 4.22257e-23 | ***            |
| digits        | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| digits        | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| digits        | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Paired t-test        | 0.00120685  | **             |
| digits        | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 0.235084    | ns             |
| digits        | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Paired t-test        | 0.422299    | ns             |
| digits        | uqvl_ka_geodesic vs quantum_euclidean | ari        | Paired t-test        | 0.779007    | ns             |
| digits        | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 0.280087    | ns             |
| digits        | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Paired t-test        | 0.702245    | ns             |
| digits        | uqvl_ka_geodesic vs spectral_knn      | ari        | Paired t-test        | 0.0416908   | *              |
| digits        | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 0.535668    | ns             |
| digits        | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 0.00711146  | **             |
| digits        | uqvl_ka_geodesic vs spectral_rbf      | ari        | Paired t-test        | 0.00382178  | **             |
| digits        | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 0.0453504   | *              |
| digits        | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Paired t-test        | 0.0965334   | ns             |
| digits        | uqvl_ka_geodesic vs ukml_classical    | ari        | Paired t-test        | 1.36989e-06 | ***            |
| digits        | uqvl_ka_geodesic vs ukml_classical    | nmi        | Paired t-test        | 0.226728    | ns             |
| digits        | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 1.39661e-05 | ***            |
| ecoli         | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 5.83187e-28 | ***            |
| ecoli         | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| ecoli         | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 0.0746212   | ns             |
| ecoli         | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 0.935399    | ns             |
| ecoli         | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 0.0466007   | *              |
| ecoli         | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Paired t-test        | 4.98427e-15 | ***            |
| ecoli         | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 0.253436    | ns             |
| ecoli         | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Paired t-test        | 0.62866     | ns             |
| ecoli         | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Paired t-test        | 0.0980642   | ns             |
| ecoli         | uqvl_ka_geodesic vs spectral_knn      | ari        | Paired t-test        | 0.793414    | ns             |
| ecoli         | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 0.0813783   | ns             |
| ecoli         | uqvl_ka_geodesic vs spectral_knn      | silhouette | Paired t-test        | 0.645317    | ns             |
| ecoli         | uqvl_ka_geodesic vs spectral_rbf      | ari        | Paired t-test        | 0.0811335   | ns             |
| ecoli         | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 0.0122277   | *              |
| ecoli         | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Paired t-test        | 0.229791    | ns             |
| ecoli         | uqvl_ka_geodesic vs ukml_classical    | ari        | Paired t-test        | 2.12979e-13 | ***            |
| ecoli         | uqvl_ka_geodesic vs ukml_classical    | nmi        | Paired t-test        | 1.78225e-09 | ***            |
| ecoli         | uqvl_ka_geodesic vs ukml_classical    | silhouette | Paired t-test        | 0.853119    | ns             |
| glass         | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 3.79048e-06 | ***            |
| glass         | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 3.79048e-06 | ***            |
| glass         | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 9.31323e-09 | ***            |
| glass         | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Paired t-test        | 0.0397816   | *              |
| glass         | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 0.784667    | ns             |
| glass         | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Paired t-test        | 1.22479e-12 | ***            |
| glass         | uqvl_ka_geodesic vs quantum_euclidean | ari        | Paired t-test        | 0.399777    | ns             |
| glass         | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Paired t-test        | 0.367617    | ns             |
| glass         | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Paired t-test        | 0.0373092   | *              |
| glass         | uqvl_ka_geodesic vs spectral_knn      | ari        | Paired t-test        | 0.000943059 | ***            |
| glass         | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 0.722528    | ns             |
| glass         | uqvl_ka_geodesic vs spectral_knn      | silhouette | Paired t-test        | 8.59675e-19 | ***            |
| glass         | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 0.0840655   | ns             |
| glass         | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 0.00619499  | **             |
| glass         | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 3.79048e-06 | ***            |
| glass         | uqvl_ka_geodesic vs ukml_classical    | ari        | Paired t-test        | 2.82867e-22 | ***            |
| glass         | uqvl_ka_geodesic vs ukml_classical    | nmi        | Paired t-test        | 5.63679e-21 | ***            |
| glass         | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 3.72529e-09 | ***            |
| ionosphere    | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 2.56543e-05 | ***            |
| ionosphere    | uqvl_ka_geodesic vs dbscan            | nmi        | Paired t-test        | 0.238207    | ns             |
| ionosphere    | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 6.17408e-12 | ***            |
| ionosphere    | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 0.0767212   | ns             |
| ionosphere    | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 0.00374443  | **             |
| ionosphere    | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 3.14787e-07 | ***            |
| ionosphere    | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 0.987049    | ns             |
| ionosphere    | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 0.306465    | ns             |
| ionosphere    | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 0.96116     | ns             |
| ionosphere    | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 0.00943319  | **             |
| ionosphere    | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 0.058394    | ns             |
| ionosphere    | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 0.0013238   | **             |
| ionosphere    | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 0.951495    | ns             |
| ionosphere    | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 0.41153     | ns             |
| ionosphere    | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 0.0244041   | *              |
| ionosphere    | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 2.6077e-08  | ***            |
| ionosphere    | uqvl_ka_geodesic vs ukml_classical    | nmi        | Paired t-test        | 9.15225e-07 | ***            |
| ionosphere    | uqvl_ka_geodesic vs ukml_classical    | silhouette | Paired t-test        | 5.18605e-05 | ***            |
| iris          | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 1.39955e-06 | ***            |
| iris          | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 0.000727954 | ***            |
| iris          | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 7.38535e-06 | ***            |
| iris          | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 0.000122194 | ***            |
| iris          | uqvl_ka_geodesic vs quantum_euclidean | ari        | Paired t-test        | 1.99571e-06 | ***            |
| iris          | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Paired t-test        | 0.000108109 | ***            |
| iris          | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Paired t-test        | 0.750047    | ns             |
| iris          | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 7.84817e-07 | ***            |
| iris          | uqvl_ka_geodesic vs spectral_knn      | nmi        | Wilcoxon signed-rank | 7.70344e-05 | ***            |
| iris          | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 1.39955e-06 | ***            |
| iris          | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 1.08753e-06 | ***            |
| iris          | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| iris          | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 1.39955e-06 | ***            |
| iris          | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 7.03333e-07 | ***            |
| moons         | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 1.02444e-07 | ***            |
| moons         | uqvl_ka_geodesic vs dbscan            | nmi        | Paired t-test        | 3.49174e-08 | ***            |
| moons         | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 2.79665e-09 | ***            |
| moons         | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 1.71053e-06 | ***            |
| moons         | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 1.71053e-06 | ***            |
| moons         | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| moons         | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 1.7246e-06  | ***            |
| moons         | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 1.7246e-06  | ***            |
| moons         | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| moons         | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 2.9891e-06  | ***            |
| moons         | uqvl_ka_geodesic vs spectral_knn      | nmi        | Wilcoxon signed-rank | 2.9891e-06  | ***            |
| moons         | uqvl_ka_geodesic vs spectral_knn      | silhouette | Paired t-test        | 5.99821e-08 | ***            |
| moons         | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 1.70192e-06 | ***            |
| moons         | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 1.70192e-06 | ***            |
| moons         | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| moons         | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 0.011616    | *              |
| moons         | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 0.0117187   | *              |
| parkinsons    | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 2.90892e-05 | ***            |
| parkinsons    | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 2.90892e-05 | ***            |
| parkinsons    | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 1.73113e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 1.76022e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 1.76022e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 1.73113e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 0.0012222   | **             |
| parkinsons    | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 0.0361675   | *              |
| parkinsons    | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Paired t-test        | 0.781336    | ns             |
| parkinsons    | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 2.90892e-05 | ***            |
| parkinsons    | uqvl_ka_geodesic vs spectral_knn      | nmi        | Wilcoxon signed-rank | 1.76022e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 1.73113e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 2.90892e-05 | ***            |
| parkinsons    | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 2.90892e-05 | ***            |
| parkinsons    | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 1.73113e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 2.90892e-05 | ***            |
| parkinsons    | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 3.23507e-06 | ***            |
| parkinsons    | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 1.73113e-06 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 0.000497312 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 0.00347516  | **             |
| pinwheel_2d   | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 0.00225452  | **             |
| pinwheel_2d   | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 0.000505488 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 0.839393    | ns             |
| pinwheel_2d   | uqvl_ka_geodesic vs quantum_euclidean | ari        | Paired t-test        | 0.00648865  | **             |
| pinwheel_2d   | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Paired t-test        | 0.0138122   | *              |
| pinwheel_2d   | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 0.00720909  | **             |
| pinwheel_2d   | uqvl_ka_geodesic vs spectral_knn      | ari        | Paired t-test        | 1.16814e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 5.67418e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 1.67018e-05 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs spectral_rbf      | ari        | Paired t-test        | 0.0564764   | ns             |
| pinwheel_2d   | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 0.114424    | ns             |
| pinwheel_2d   | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 0.0212861   | *              |
| pinwheel_2d   | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 0.000664738 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 0.000602179 | ***            |
| pinwheel_2d   | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 0.0010053   | **             |
| sonar         | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 0.140283    | ns             |
| sonar         | uqvl_ka_geodesic vs dbscan            | nmi        | Paired t-test        | 2.01186e-08 | ***            |
| sonar         | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 6.6385e-06  | ***            |
| sonar         | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 0.0840655   | ns             |
| sonar         | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Wilcoxon signed-rank | 0.983834    | ns             |
| sonar         | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| sonar         | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 0.919297    | ns             |
| sonar         | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 0.839393    | ns             |
| sonar         | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Paired t-test        | 0.671351    | ns             |
| sonar         | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 0.002987    | **             |
| sonar         | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 0.00012324  | ***            |
| sonar         | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 0.0208499   | *              |
| sonar         | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 0.583757    | ns             |
| sonar         | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Wilcoxon signed-rank | 0.887195    | ns             |
| sonar         | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 0.000729602 | ***            |
| sonar         | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 0.00821504  | **             |
| sonar         | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 0.0936669   | ns             |
| sonar         | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 1.86265e-08 | ***            |
| three_circles | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 4.42192e-06 | ***            |
| three_circles | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 2.7623e-06  | ***            |
| three_circles | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 8.00937e-08 | ***            |
| three_circles | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Paired t-test        | 0.355835    | ns             |
| three_circles | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 0.324124    | ns             |
| three_circles | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 0.00403179  | **             |
| three_circles | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 1.06096e-05 | ***            |
| three_circles | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 9.22009e-06 | ***            |
| three_circles | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 5.9735e-06  | ***            |
| three_circles | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| three_circles | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 5.1207e-22  | ***            |
| three_circles | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 5.71832e-07 | ***            |
| three_circles | uqvl_ka_geodesic vs spectral_rbf      | ari        | Paired t-test        | 3.01405e-24 | ***            |
| three_circles | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 1.07817e-23 | ***            |
| three_circles | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| three_circles | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 1.86265e-09 | ***            |
| three_circles | uqvl_ka_geodesic vs ukml_classical    | nmi        | Paired t-test        | 1.06672e-17 | ***            |
| three_circles | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 6.91041e-07 | ***            |
| varied        | uqvl_ka_geodesic vs dbscan            | ari        | Wilcoxon signed-rank | 6.14673e-08 | ***            |
| varied        | uqvl_ka_geodesic vs dbscan            | nmi        | Wilcoxon signed-rank | 1.02445e-07 | ***            |
| varied        | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 9.31323e-09 | ***            |
| varied        | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Paired t-test        | 0.00210506  | **             |
| varied        | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 0.000945411 | ***            |
| varied        | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 0.229654    | ns             |
| varied        | uqvl_ka_geodesic vs quantum_euclidean | ari        | Wilcoxon signed-rank | 0.217207    | ns             |
| varied        | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 0.0619159   | ns             |
| varied        | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 0.0370045   | *              |
| varied        | uqvl_ka_geodesic vs spectral_knn      | ari        | Wilcoxon signed-rank | 0.152836    | ns             |
| varied        | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 0.0929783   | ns             |
| varied        | uqvl_ka_geodesic vs spectral_knn      | silhouette | Wilcoxon signed-rank | 0.000355039 | ***            |
| varied        | uqvl_ka_geodesic vs spectral_rbf      | ari        | Wilcoxon signed-rank | 0.00132332  | **             |
| varied        | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 0.000273684 | ***            |
| varied        | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Wilcoxon signed-rank | 0.584713    | ns             |
| varied        | uqvl_ka_geodesic vs ukml_classical    | ari        | Wilcoxon signed-rank | 0.0470538   | *              |
| varied        | uqvl_ka_geodesic vs ukml_classical    | nmi        | Wilcoxon signed-rank | 0.138887    | ns             |
| varied        | uqvl_ka_geodesic vs ukml_classical    | silhouette | Wilcoxon signed-rank | 0.0138171   | *              |
| vehicle       | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 2.11273e-16 | ***            |
| vehicle       | uqvl_ka_geodesic vs dbscan            | nmi        | Paired t-test        | 6.12067e-14 | ***            |
| vehicle       | uqvl_ka_geodesic vs dbscan            | silhouette | Wilcoxon signed-rank | 2.68854e-05 | ***            |
| vehicle       | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Wilcoxon signed-rank | 0.0345367   | *              |
| vehicle       | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 0.0146708   | *              |
| vehicle       | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Wilcoxon signed-rank | 1.86265e-08 | ***            |
| vehicle       | uqvl_ka_geodesic vs quantum_euclidean | ari        | Paired t-test        | 0.252744    | ns             |
| vehicle       | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Paired t-test        | 0.125304    | ns             |
| vehicle       | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Wilcoxon signed-rank | 0.597808    | ns             |
| vehicle       | uqvl_ka_geodesic vs spectral_knn      | ari        | Paired t-test        | 0.882875    | ns             |
| vehicle       | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 0.320959    | ns             |
| vehicle       | uqvl_ka_geodesic vs spectral_knn      | silhouette | Paired t-test        | 0.000771501 | ***            |
| vehicle       | uqvl_ka_geodesic vs spectral_rbf      | ari        | Paired t-test        | 0.716201    | ns             |
| vehicle       | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 0.435549    | ns             |
| vehicle       | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Paired t-test        | 1.47119e-05 | ***            |
| vehicle       | uqvl_ka_geodesic vs ukml_classical    | ari        | Paired t-test        | 6.04017e-06 | ***            |
| vehicle       | uqvl_ka_geodesic vs ukml_classical    | nmi        | Paired t-test        | 0.0926864   | ns             |
| vehicle       | uqvl_ka_geodesic vs ukml_classical    | silhouette | Paired t-test        | 0.0736894   | ns             |
| wine          | uqvl_ka_geodesic vs dbscan            | ari        | Paired t-test        | 1.67659e-38 | ***            |
| wine          | uqvl_ka_geodesic vs dbscan            | nmi        | Paired t-test        | 1.57004e-38 | ***            |
| wine          | uqvl_ka_geodesic vs dbscan            | silhouette | Paired t-test        | 1.13987e-24 | ***            |
| wine          | uqvl_ka_geodesic vs kernel_kmeans     | ari        | Paired t-test        | 3.25316e-22 | ***            |
| wine          | uqvl_ka_geodesic vs kernel_kmeans     | nmi        | Paired t-test        | 1.08358e-22 | ***            |
| wine          | uqvl_ka_geodesic vs kernel_kmeans     | silhouette | Paired t-test        | 2.38605e-18 | ***            |
| wine          | uqvl_ka_geodesic vs quantum_euclidean | ari        | Paired t-test        | 0.633877    | ns             |
| wine          | uqvl_ka_geodesic vs quantum_euclidean | nmi        | Wilcoxon signed-rank | 0.301569    | ns             |
| wine          | uqvl_ka_geodesic vs quantum_euclidean | silhouette | Paired t-test        | 0.127525    | ns             |
| wine          | uqvl_ka_geodesic vs spectral_knn      | ari        | Paired t-test        | 1.78722e-17 | ***            |
| wine          | uqvl_ka_geodesic vs spectral_knn      | nmi        | Paired t-test        | 5.43234e-09 | ***            |
| wine          | uqvl_ka_geodesic vs spectral_knn      | silhouette | Paired t-test        | 9.88693e-23 | ***            |
| wine          | uqvl_ka_geodesic vs spectral_rbf      | ari        | Paired t-test        | 1.08645e-08 | ***            |
| wine          | uqvl_ka_geodesic vs spectral_rbf      | nmi        | Paired t-test        | 0.00989571  | **             |
| wine          | uqvl_ka_geodesic vs spectral_rbf      | silhouette | Paired t-test        | 1.22529e-05 | ***            |
| wine          | uqvl_ka_geodesic vs ukml_classical    | ari        | Paired t-test        | 2.47177e-16 | ***            |
| wine          | uqvl_ka_geodesic vs ukml_classical    | nmi        | Paired t-test        | 2.29869e-15 | ***            |
| wine          | uqvl_ka_geodesic vs ukml_classical    | silhouette | Paired t-test        | 1.02246e-24 | ***            |
