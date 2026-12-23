# Descent beat

[Plan](plan.md), frozen before the score. [score.py](score.py) needs Python 3 and NumPy (we used 3.13.12 and 2.4.6) and two files of [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), which stay outside this repository. It checks the SHA-256 of the first.

~~~sh
python3 -I experiments/descent-beat/score.py clall.txt ListOfTagsUsed.txt count
python3 -I experiments/descent-beat/score.py clall.txt ListOfTagsUsed.txt dev
python3 -I experiments/descent-beat/score.py clall.txt ListOfTagsUsed.txt score
python3 -I experiments/descent-beat/checks.py clall.txt ListOfTagsUsed.txt score
~~~
