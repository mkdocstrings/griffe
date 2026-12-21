# Griffe

[![ci](https://github.com/mkdocstrings/griffe/workflows/ci/badge.svg)](https://github.com/mkdocstrings/griffe/actions?query=workflow%3Aci)
[![documentation](https://img.shields.io/badge/docs-zensical-FF9100.svg?style=flat)](https://mkdocstrings.github.io/griffe/)
[![pypi version](https://img.shields.io/pypi/v/griffe.svg)](https://pypi.org/project/griffe/)
[![radicle](https://img.shields.io/badge/rad-clone-6666FF.svg?style=flat)](https://app.radicle.at/nodes/seed.radicle.at/rad:z4M5XTPDD4Wh1sm8iPCenF85J3z8Z)

<img src="https://raw.githubusercontent.com/mkdocstrings/griffe/main/logo.svg" alt="Griffe logo, created by François Rozet" width="200" align="right">

Signatures for entire Python programs. Extract the structure, the frame, the skeleton of your project, to generate API documentation or find breaking changes in your API.

Griffe, pronounced "grif" (`/ɡʁif/`), is a french word that means "claw",
but also "signature" in a familiar way. "On reconnaît bien là sa griffe."

- [User guide](https://mkdocstrings.github.io/griffe/guide/users/)
- [Contributor guide](https://mkdocstrings.github.io/griffe/guide/contributors/)
- [API reference](https://mkdocstrings.github.io/griffe/reference/api/)

## Installation

```bash
pip install griffe
```

With [`uv`](https://docs.astral.sh/uv/):

```bash
uv tool install griffe
```

## Usage

### Dump JSON-serialized API

**On the command line**, pass the names of packages to the `griffe dump` command:

```console
$ griffe dump httpx fastapi
{
  "httpx": {
    "name": "httpx",
    ...
  },
  "fastapi": {
    "name": "fastapi",
    ...
  }
}
```

See the [Serializing chapter](https://mkdocstrings.github.io/griffe/guide/users/serializing/) for more examples.

### Check for API breaking changes

Pass a relative path to the `griffe check` command:

```console
$ griffe check mypackage --verbose
mypackage/mymodule.py:10: MyClass.mymethod(myparam):
Parameter kind was changed:
  Old: positional or keyword
  New: keyword-only
```

For `src` layouts:

```console
$ griffe check --search src mypackage --verbose
src/mypackage/mymodule.py:10: MyClass.mymethod(myparam):
Parameter kind was changed:
  Old: positional or keyword
  New: keyword-only
```

It's also possible to directly **check packages from PyPI.org**
(or other indexes configured through `PIP_INDEX_URL`).
This feature requires that you install Griffe with the `pypi` extra:

```bash
pip install griffe[pypi]
```

The command syntax is:

```bash
griffe check package_name -b project-name==2.0 -a project-name==1.0
```

See the [Checking chapter](https://mkdocstrings.github.io/griffe/guide/users/checking/) for more examples.

### Load and navigate data with Python

**With Python**, loading a package:

```python
import griffe

fastapi = griffe.load("fastapi")
```

Finding breaking changes:

```python
import griffe

previous = griffe.load_git("mypackage", ref="0.2.0")
current = griffe.load("mypackage")

for breakage in griffe.find_breaking_changes(previous, current):
    ...
```

See the [Loading chapter](https://mkdocstrings.github.io/griffe/guide/users/loading/) for more examples.

## Sponsors

<div id="sponsors" style="text-align: center;">
<div id="premium-sponsors">
<div id="bronze-sponsors"><b>Bronze sponsors</b><p>
<a href="https://www.nixtla.io/"><picture><source media="(prefers-color-scheme: light)" srcset="https://www.nixtla.io/img/logo/full-black.svg"><source media="(prefers-color-scheme: dark)" srcset="https://www.nixtla.io/img/logo/full-white.svg"><img alt="Nixtla" src="https://www.nixtla.io/img/logo/full-black.svg" style="height: 60px; "></picture></a><br>
</p><hr></div>
</div>
<p>
<a href="https://github.com/tiangolo"><img alt="tiangolo" src="https://avatars.githubusercontent.com/u/1326112?u=cb5d06e73a9e1998141b1641aa88e443c6717651&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/kolenaIO"><img alt="kolenaIO" src="https://avatars.githubusercontent.com/u/77010818?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/rstudio-sponsorship"><img alt="rstudio-sponsorship" src="https://avatars.githubusercontent.com/u/58949051?u=0c471515dd18111be30dfb7669ed5e778970959b&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/BenHammersley"><img alt="BenHammersley" src="https://avatars.githubusercontent.com/u/99436?u=4499a7b507541045222ee28ae122dbe3c8d08ab5&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/samuelcolvin"><img alt="samuelcolvin" src="https://avatars.githubusercontent.com/u/4039449?u=42eb3b833047c8c4b4f647a031eaef148c16d93f&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/machow"><img alt="machow" src="https://avatars.githubusercontent.com/u/2574498?u=c41e3d2f758a05102d8075e38d67b9c17d4189d7&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/analog-cbarber"><img alt="analog-cbarber" src="https://avatars.githubusercontent.com/u/7408243?u=fe0e7bf2882d1c9c901a341c2502e1518466527a&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/trevorWieland"><img alt="trevorWieland" src="https://avatars.githubusercontent.com/u/28811461?u=74cc0e3756c1d4e3d66b5c396e1d131ea8a10472&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/femtomc"><img alt="femtomc" src="https://avatars.githubusercontent.com/u/34410036?u=f13a71daf2a9f0d2da189beaa94250daa629e2d8&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/butterlyn"><img alt="butterlyn" src="https://avatars.githubusercontent.com/u/53323535?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/livingbio"><img alt="livingbio" src="https://avatars.githubusercontent.com/u/10329983?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/NemetschekAllplan"><img alt="NemetschekAllplan" src="https://avatars.githubusercontent.com/u/912034?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/15r10nk"><img alt="15r10nk" src="https://avatars.githubusercontent.com/u/44680962?u=f04826446ff165742efa81e314bd03bf1724d50e&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/rodolphebarbanneau"><img alt="rodolphebarbanneau" src="https://avatars.githubusercontent.com/u/46493454?u=6c405452a40c231cdf0b68e97544e07ee956a733&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/RapidataAI"><img alt="RapidataAI" src="https://avatars.githubusercontent.com/u/104209891?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/theSymbolSyndicate"><img alt="theSymbolSyndicate" src="https://avatars.githubusercontent.com/u/111542255?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/cmarqu"><img alt="cmarqu" src="https://avatars.githubusercontent.com/u/360986?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ChargeStorm"><img alt="ChargeStorm" src="https://avatars.githubusercontent.com/u/26000165?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/charmed-kubernetes"><img alt="charmed-kubernetes" src="https://github.com/charmed-kubernetes.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/canonical"><img alt="canonical" src="https://github.com/canonical.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/roboflow"><img alt="roboflow" src="https://avatars.githubusercontent.com/u/53104118?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/Cusp-AI"><img alt="Cusp-AI" src="https://avatars.githubusercontent.com/u/178170649?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ofek"><img alt="ofek" src="https://avatars.githubusercontent.com/u/9677399?u=386c330f212ce467ce7119d9615c75d0e9b9f1ce&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/activeloopai"><img alt="activeloopai" src="https://avatars.githubusercontent.com/u/34816118?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/MarcoGorelli"><img alt="MarcoGorelli" src="https://avatars.githubusercontent.com/u/33491632?u=7de3a749cac76a60baca9777baf71d043a4f884d&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ssbarnea"><img alt="ssbarnea" src="https://avatars.githubusercontent.com/u/102495?u=c7bd9ddf127785286fc939dd18cb02db0a453bce&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ramnes"><img alt="ramnes" src="https://avatars.githubusercontent.com/u/835072?u=3fca03c3ba0051e2eb652b1def2188a94d1e1dc2&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/getsentry"><img alt="getsentry" src="https://github.com/getsentry.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/tlambert03"><img alt="tlambert03" src="https://avatars.githubusercontent.com/u/1609449?u=922abf0524b47739b37095e553c99488814b05db&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/EricJayHartman"><img alt="EricJayHartman" src="https://avatars.githubusercontent.com/u/9259499?u=7e58cc7ec0cd3e85b27aec33656aa0f6612706dd&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/square"><img alt="square" src="https://github.com/square.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/blakeNaccarato"><img alt="blakeNaccarato" src="https://avatars.githubusercontent.com/u/20692450?u=bb919218be30cfa994514f4cf39bb2f7cf952df4&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/block"><img alt="block" src="https://github.com/block.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/doublegate"><img alt="doublegate" src="https://github.com/doublegate.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/tiendil"><img alt="tiendil" src="https://github.com/tiendil.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/bsoyka"><img alt="bsoyka" src="https://github.com/bsoyka.png" style="height: 32px; border-radius: 100%;"></a>
</p></div>

And 4 more private sponsors.

### Past sponsors

<div id="past-sponsors" style="text-align: center;">
<p>
<a href="https://github.com/pydantic"><img alt="pydantic" src="https://avatars.githubusercontent.com/u/110818415?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/Quansight-Labs"><img alt="Quansight-Labs" src="https://avatars.githubusercontent.com/u/42948208?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/squidfunk"><img alt="squidfunk" src="https://avatars.githubusercontent.com/u/932156?u=0253600adee0250b25f0cca6681da25e839197b3&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/logfire"><img alt="logfire" src="https://avatars.githubusercontent.com/u/54740855?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/siemens"><img alt="siemens" src="https://avatars.githubusercontent.com/u/624020?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/github"><img alt="github" src="https://avatars.githubusercontent.com/u/9919?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/schlich"><img alt="schlich" src="https://avatars.githubusercontent.com/u/21191435?u=6f1240adb68f21614d809ae52d66509f46b1e877&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/strawberry-graphql"><img alt="strawberry-graphql" src="https://avatars.githubusercontent.com/u/48071860?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/willmcgugan"><img alt="willmcgugan" src="https://avatars.githubusercontent.com/u/554369?u=1c943ad52c5b7eb8b04a217c69c1f43eeb7c915c&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/medecau"><img alt="medecau" src="https://avatars.githubusercontent.com/u/59870?u=f9341c95adaba780828162fd4c7442357ecfcefa&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/okio-ai"><img alt="okio-ai" src="https://avatars.githubusercontent.com/u/126168518?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/laenan8466"><img alt="laenan8466" src="https://avatars.githubusercontent.com/u/21331242?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/OdinManiac"><img alt="OdinManiac" src="https://avatars.githubusercontent.com/u/22727172?u=36ab20970f7f52ae8e7eb67b7fcf491fee01ac22&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/cmclaughlin"><img alt="cmclaughlin" src="https://avatars.githubusercontent.com/u/1061109?u=ddf6eec0edd2d11c980f8c3aa96e3d044d4e0468&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/blaisep"><img alt="blaisep" src="https://avatars.githubusercontent.com/u/254456?u=97d584b7c0a6faf583aa59975df4f993f671d121&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/cdwilson"><img alt="cdwilson" src="https://avatars.githubusercontent.com/u/14631?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/Alphadelta14"><img alt="Alphadelta14" src="https://avatars.githubusercontent.com/u/480845?u=31105ab93bb57b93246c9f34a7cb5b7206cc3753&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/leodevian"><img alt="leodevian" src="https://avatars.githubusercontent.com/u/167141781?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/lovelydinosaur"><img alt="lovelydinosaur" src="https://avatars.githubusercontent.com/u/647359?u=e576143c4bc15fc44c9bf42f04ff92f4fdc5955f&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/wrath-codes"><img alt="wrath-codes" src="https://avatars.githubusercontent.com/u/90050913?u=bef82e844613b6ccb314960aea632482e7726e80&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/wu-vincent"><img alt="wu-vincent" src="https://avatars.githubusercontent.com/u/8433134?u=6c5797ac4f8b471c720bdc5567ead61a29c4f4f6&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/NyckelAI"><img alt="NyckelAI" src="https://avatars.githubusercontent.com/u/78180924?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/matankley"><img alt="matankley" src="https://avatars.githubusercontent.com/u/69151308?u=1e60a6427a3d3a3deb34b2f558c8baa42b1a8d68&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/axgkl"><img alt="axgkl" src="https://avatars.githubusercontent.com/u/9989548?u=72369271dc6c959ac4b6fa433b12184a852a750f&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/SuperCowPowers"><img alt="SuperCowPowers" src="https://avatars.githubusercontent.com/u/6900187?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ipseitas"><img alt="ipseitas" src="https://avatars.githubusercontent.com/u/171422617?u=3d2af8f411cd195660140279be305d22b7980243&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/plotly"><img alt="plotly" src="https://avatars.githubusercontent.com/u/5997976?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/cs01"><img alt="cs01" src="https://avatars.githubusercontent.com/u/5715368?u=fa936e2b6e847041f343c83d2a7617c94ddc14c7&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/KC3ZVD"><img alt="KC3ZVD" src="https://avatars.githubusercontent.com/u/182820472?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/loopj"><img alt="loopj" src="https://avatars.githubusercontent.com/u/104009?u=da80977f49379090c2cc4fc906e8b2bae8442475&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/mmacy"><img alt="mmacy" src="https://avatars.githubusercontent.com/u/13394541?u=249831ba65120ef578c4c94749a08830d4eece5e&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/chrieke"><img alt="chrieke" src="https://avatars.githubusercontent.com/u/12833517?u=83e50879588e6ee792bd4783cd12b89bbcbe2c0b&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/squashed-migrations"><img alt="squashed-migrations" src="https://avatars.githubusercontent.com/u/78602249?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/patrick91"><img alt="patrick91" src="https://avatars.githubusercontent.com/u/667029?u=e35958a75ac1f99c81b4bc99e22db8cd665ae7f0&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/Investigamer"><img alt="Investigamer" src="https://avatars.githubusercontent.com/u/92750180?u=3fbd2ac0f30e2e27f36a02c82bc9b70594db5741&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/PGijsbers"><img alt="PGijsbers" src="https://avatars.githubusercontent.com/u/15890747?u=196ad33413bb6ac3f04a1e0c51a3afd57ff625d1&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ma7dev"><img alt="ma7dev" src="https://avatars.githubusercontent.com/u/17136125?u=2612961eeb65d8d06125af49b27ee191a2c03d26&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/EvieePy"><img alt="EvieePy" src="https://avatars.githubusercontent.com/u/29671945?u=d4e0dbe6baacabc42d08c8d53a85b0ac0f15fb65&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/RafaelWO"><img alt="RafaelWO" src="https://avatars.githubusercontent.com/u/38643099?u=56c676f024667ee416dc8b1cdf0c2611b9dc994f&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/gamer-6969"><img alt="gamer-6969" src="https://avatars.githubusercontent.com/u/78274246?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/jonghwanhyeon"><img alt="jonghwanhyeon" src="https://avatars.githubusercontent.com/u/1588996?u=dc49a5d887be7132111b6ca3d847eff0c4c05e8a&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/karolzlot"><img alt="karolzlot" src="https://avatars.githubusercontent.com/u/11590960?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/KyleKing"><img alt="KyleKing" src="https://avatars.githubusercontent.com/u/3784339?u=59f8cc4f32bd1a7975775b985e3bee10bfc009d4&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/mqje"><img alt="mqje" src="https://avatars.githubusercontent.com/u/26004843?v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/tarsil"><img alt="tarsil" src="https://avatars.githubusercontent.com/u/11027931?u=854cfdb91508a0663fea4dfddefa31a451cac2aa&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/Mai0313"><img alt="Mai0313" src="https://avatars.githubusercontent.com/u/21039366?u=289566de49000eb197676adebe4a8d49a3d2b29b&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/EdDanileyko"><img alt="EdDanileyko" src="https://avatars.githubusercontent.com/u/22099635?u=4adcc37fa34581a147ea00036201850ebf2a7ad6&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/yourkin"><img alt="yourkin" src="https://avatars.githubusercontent.com/u/178984?u=b43a7e5f8818f7d9083d3b110118d9c27d48a794&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/bskinn"><img alt="bskinn" src="https://github.com/bskinn.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/mega-jpg"><img alt="mega-jpg" src="https://github.com/mega-jpg.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/niccokunzmann"><img alt="niccokunzmann" src="https://github.com/niccokunzmann.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/vinogradovkonst"><img alt="vinogradovkonst" src="https://github.com/vinogradovkonst.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ragingenby"><img alt="ragingenby" src="https://github.com/ragingenby.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/ozeranskii"><img alt="ozeranskii" src="https://github.com/ozeranskii.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/xerrion"><img alt="xerrion" src="https://github.com/xerrion.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/dabrowski-adam"><img alt="dabrowski-adam" src="https://github.com/dabrowski-adam.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/matias-ceau"><img alt="matias-ceau" src="https://github.com/matias-ceau.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/brittek"><img alt="brittek" src="https://github.com/brittek.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/carterperez-dev"><img alt="carterperez-dev" src="https://github.com/carterperez-dev.png" style="height: 32px; border-radius: 100%;"></a>
<a href="https://github.com/Kaveesha-Induwara"><img alt="Kaveesha-Induwara" src="https://avatars.githubusercontent.com/u/72741520?u=a96adc5e2a5b9b4b8800bb707f10ae5f2a9b7c4a&amp;v=4" style="height: 32px; border-radius: 100%;"></a>
</p></div>

And 22 more private sponsors.

*All my sponsors are displayed here. Their interest in this specific project may vary.*
