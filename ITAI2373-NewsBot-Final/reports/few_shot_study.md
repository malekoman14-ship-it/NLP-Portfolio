# Bonus research · How many labeled articles does NewsBot need?

The study simulates a low-label setting using the five existing BBC categories. Each trial fits a new TF-IDF and logistic-regression pipeline from scratch, using 2, 5, 10, or 25 labeled examples per category. Regularization is fixed at C=2 and the sample draw is repeated with five predetermined seeds. Every trial uses the same 360-article held-out set. TF-IDF is fitted only on the sampled training articles.

| Examples per category | Labeled articles | Mean accuracy | Mean macro F1 |
| ---: | ---: | ---: | ---: |
| 2 | 10 | 76.22% | 75.22% |
| 5 | 25 | 88.11% | 87.88% |
| 10 | 50 | 92.39% | 92.22% |
| 25 | 125 | 94.94% | 94.83% |

Mean macro F1 rose by 19.62 percentage points between 2 and 25 examples per category. With 25 examples per category, the lower-label model finished about 1.97 points behind the separately tuned full-training baseline of 96.80%. Individual runs and across-seed standard deviations are in the two CSV files. The five draws quantify sensitivity to which training articles were selected. The study uses a fixed BBC split with known categories, so evaluation on newly defined categories or other publishers remains open.
