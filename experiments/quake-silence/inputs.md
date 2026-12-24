# Inputs

**Earthquakes.** `https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&orderby=time-asc&…`, read on 24 December 2026. The live catalogue may change.

| File | Rest of the query | SHA-256 |
| --- | --- | --- |
| hawaii-a.csv | starttime=2007-08-01, endtime=2013-01-01, latitude=19.58, longitude=-156.02, maxradiuskm=300, minmagnitude=2.5, eventtype=earthquake | `5e17a6c1cd4881f1d8300a273fb054fa5c287bb268b597f5041e80406bfec33f` |
| hawaii-b.csv | the same, 2013-01-01 to 2019-12-31 | `f2321ddbf2d93f1179f14978b6faa9ab55f42655f08eb140e5ba866a42ab9e71` |
| hawaii-collapse-alltypes.csv | 2018-04-01 to 2018-09-30, latitude=19.4, longitude=-155.28, maxradiuskm=10, minmagnitude=4.5, any event type (the collapse of the Kīlauea summit) | `0a291c286b5405e6ca3c9d17d4786a0e608a1e4edb059dc8b48590d85b704f5c` |
| marianas.csv | 2010-01-01 to 2019-12-31, latitude=15.2, longitude=145.6, maxradiuskm=400, minmagnitude=3, eventtype=earthquake | `6f7247cf78dfda12b3bd56b9a72cf9751df3687024dbcbc7a468ca01e2176912` |

**Sound.** The list of files in `pifsc/audio/pipan_10/` has 53,492 entries, SHA-256 of our copy of the list `12ad881d1b608f675d475daa82c4f4c21fd24ad58c8165ae05d9a9ee33b38a92`. The sound itself is read by byte range and not kept, so there is no checksum of it.

**Our tables.** SHA-256:

```
7eeb0aa77303ec50047e76e10b9e793dad7e40115ef03821fe53c6fb7730321c  times.csv
913d7577f3075d64c0172cc4ca929236763b41ddd96ef10287c55c13a4f4bd09  peeks.csv
4b708649f317fa09bfb8330328b8098fe447e885e39dad478aa31bbd73ee6ca0  low.csv
5c0206f8996911fa5294820b4ea532775ac3ad72b871e696217fb9a5f695296e  before.csv
0e6a7e08963ddf6f2bf9e71b938bd9aaa6b1273411238d7c1abbc806172db70e  after-made-up.csv
```

After the score: `after.csv` `60d9856f52524e0e78083bb2e9f7fbe39b67182106155be0ba77e76402a3665e`, `pieces.csv` `6b5be302b9df2343230a1c3ed3e5a05b1ed256753944633d681752c39885b43a`.
