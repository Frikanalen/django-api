# Changelog

## [4.1.0](https://github.com/Frikanalen/django-api/compare/v4.0.0...v4.1.0) (2026-12-26)


### Features

* **news:** let a bulletin carry a news article for the website ([#216](https://github.com/Frikanalen/django-api/issues/216)) ([9ec2e69](https://github.com/Frikanalen/django-api/commit/9ec2e693a3ca903537b696bd32b6c1b405802049))


### Bug Fixes

* **auth:** store user emails in lower case and log in case-insensitively ([#214](https://github.com/Frikanalen/django-api/issues/214)) ([8b1189e](https://github.com/Frikanalen/django-api/commit/8b1189e623932bcf52da0058850b020afd7884a2))
* **chart:** staging refresh finds its tables after pg_restore ([#215](https://github.com/Frikanalen/django-api/issues/215)) ([9b4cf1e](https://github.com/Frikanalen/django-api/commit/9b4cf1e9d84ec962e7e44d20c5b9ac73de5c566b))
* **stortinget:** keep Democracy Now! rerun videos, unpublished ([#208](https://github.com/Frikanalen/django-api/issues/208)) ([fc4b635](https://github.com/Frikanalen/django-api/commit/fc4b6356e27b4b0511db92e93e058e891dfe7dbd))

## [4.0.0](https://github.com/Frikanalen/django-api/compare/v3.16.0...v4.0.0) (2026-12-01)


### ⚠ BREAKING CHANGES

* GET /api/videos/<id>/upload_token and POST /api/videos/<id>/upload_token/verify are removed. Ingest older than 1.6.0 cannot authorize uploads against this release.

### Features

* drop Video.upload_token and the upload_token endpoints ([#204](https://github.com/Frikanalen/django-api/issues/204)) ([0301a07](https://github.com/Frikanalen/django-api/commit/0301a0717c6f17a1a3d24b27766157837665ab15))

## [3.16.0](https://github.com/Frikanalen/django-api/compare/v3.15.0...v3.16.0) (2026-12-01)


### Features

* **api:** collect CSP violation reports at /api/csp-report ([#205](https://github.com/Frikanalen/django-api/issues/205)) ([6784cc6](https://github.com/Frikanalen/django-api/commit/6784cc62de807dc39df7673212027cb518e9652a))

## [3.15.0](https://github.com/Frikanalen/django-api/compare/v3.14.1...v3.15.0) (2026-11-27)


### Features

* GET /api/videos/&lt;id&gt;/upload, the upload authorization ([#202](https://github.com/Frikanalen/django-api/issues/202)) ([af84370](https://github.com/Frikanalen/django-api/commit/af843707634cdcce47aa3d57167be98e095d3d1c))


### Bug Fixes

* **jukebox:** no repeats in a window, graphics instead of crammed clips ([#203](https://github.com/Frikanalen/django-api/issues/203)) ([d7bd1c2](https://github.com/Frikanalen/django-api/commit/d7bd1c23df83364109b4c29165389d995a9b07c5))
* **stortinget:** the DN rerun takes the master even when nothing was recorded ([#199](https://github.com/Frikanalen/django-api/issues/199)) ([f381483](https://github.com/Frikanalen/django-api/commit/f381483a30a2e85259c9abf70da16da9d58f2a77))

## [3.14.1](https://github.com/Frikanalen/django-api/compare/v3.14.0...v3.14.1) (2026-11-26)


### Bug Fixes

* **scheduling:** judge a keeper booking by the keeper's clock, not the wall clock ([#198](https://github.com/Frikanalen/django-api/issues/198)) ([31d488e](https://github.com/Frikanalen/django-api/commit/31d488e56badfa09b9edcded439b6f786bafb185))
* **scheduling:** recipes never air an unpublished video ([#195](https://github.com/Frikanalen/django-api/issues/195)) ([3de7eda](https://github.com/Frikanalen/django-api/commit/3de7eda9627605b16875ae29463cc33d2b900681))
* **stortinget:** book Democracy Now! live every weekday, days ahead ([#197](https://github.com/Frikanalen/django-api/issues/197)) ([ccf27ca](https://github.com/Frikanalen/django-api/commit/ccf27ca007db5e28411a04fc77a35f66b76d157b))

## [3.14.0](https://github.com/Frikanalen/django-api/compare/v3.13.0...v3.14.0) (2026-11-26)


### Features

* **api:** read and record a video's ffprobe report at /videos/{id}/media_metadata ([#193](https://github.com/Frikanalen/django-api/issues/193)) ([a8192dc](https://github.com/Frikanalen/django-api/commit/a8192dcda9e58a58fba8d818eb9ceaa16ba2f7b8))

## [3.13.0](https://github.com/Frikanalen/django-api/compare/v3.12.1...v3.13.0) (2026-11-25)


### Features

* **airlog:** staff air log, a week of what aired, listed from the recorder's folder ([#189](https://github.com/Frikanalen/django-api/issues/189)) ([6d65ca8](https://github.com/Frikanalen/django-api/commit/6d65ca872d6459613eee88d64d1423949c2b8705))
* **recordings:** prefer the source's master over the recording ([#184](https://github.com/Frikanalen/django-api/issues/184)) ([3ee70ab](https://github.com/Frikanalen/django-api/commit/3ee70ab49a758459209c1e7426cd2489e202ebda))
* **scheduling:** deleting a video takes it out of grants and refills the time ([#188](https://github.com/Frikanalen/django-api/issues/188)) ([9d41097](https://github.com/Frikanalen/django-api/commit/9d410970295d96d905dfcdbb96193be7437c3a92))
* **stortinget:** delete the DN rerun's videos once they're used ([#192](https://github.com/Frikanalen/django-api/issues/192)) ([cd523f7](https://github.com/Frikanalen/django-api/commit/cd523f752b215dccd057ed1beb3985821d683abc))
* **stortinget:** DN rerun from the master, and the jukebox fills what the keeper's bookings leave ([#186](https://github.com/Frikanalen/django-api/issues/186)) ([cf501f0](https://github.com/Frikanalen/django-api/commit/cf501f01defb15d98e1f79f0f5b4162882bc999e))


### Bug Fixes

* **stortinget:** the DN rerun switches to the master even after a jukebox top-up ([#191](https://github.com/Frikanalen/django-api/issues/191)) ([8082f65](https://github.com/Frikanalen/django-api/commit/8082f6594a6beb688f9f986b70c7cb4d0b32d242))
* **stortinget:** the keeper's jukebox airs nothing shorter than two minutes ([#187](https://github.com/Frikanalen/django-api/issues/187)) ([1620719](https://github.com/Frikanalen/django-api/commit/1620719a78ea786f292c2705dc13dd7b9311ceb4))

## [3.12.1](https://github.com/Frikanalen/django-api/compare/v3.12.0...v3.12.1) (2026-11-24)


### Bug Fixes

* **chart:** staging's weekly refresh fails the ingest queue it copies from prod ([#181](https://github.com/Frikanalen/django-api/issues/181)) ([dbcabe6](https://github.com/Frikanalen/django-api/commit/dbcabe6af5ea9012546574a1063476af0e85bf7f))
* recording clean-up, moving grants later, staging refresh keeps its logins ([#182](https://github.com/Frikanalen/django-api/issues/182)) ([bad65d1](https://github.com/Frikanalen/django-api/commit/bad65d1685e2bb2c9194c21adcdf07b7748d5c67))
* **recordings:** don't sweep a path whose window has just ended ([#183](https://github.com/Frikanalen/django-api/issues/183)) ([a322867](https://github.com/Frikanalen/django-api/commit/a3228670da95b6e9542d4a7df95b71019add733b))


### Documentation

* **adr:** ADR 0001 airtime grants, with what was built ([#178](https://github.com/Frikanalen/django-api/issues/178)) ([0422d63](https://github.com/Frikanalen/django-api/commit/0422d63754da43820ed40dfb78e94892d738ce27))
* **adr:** bring ADR 0001 up to date with airtime grants as built ([#179](https://github.com/Frikanalen/django-api/issues/179)) ([176e6ef](https://github.com/Frikanalen/django-api/commit/176e6ef13fa5689931c689cd838330a0933fc975))

## [3.12.0](https://github.com/Frikanalen/django-api/compare/v3.11.0...v3.12.0) (2026-11-23)


### Features

* **api:** public read of the regular slots in force ([#162](https://github.com/Frikanalen/django-api/issues/162)) ([a219460](https://github.com/Frikanalen/django-api/commit/a2194606ef62b6f9ca20812c4207d18b6ea4bbf9))
* **chart:** weekly staging database refresh from prod's dump ([#169](https://github.com/Frikanalen/django-api/issues/169)) ([0ff5ba1](https://github.com/Frikanalen/django-api/commit/0ff5ba12273f61ccf480b0a386a9ee87edcd6446))
* **grants:** mark the station's own airtime in the public grants ([#165](https://github.com/Frikanalen/django-api/issues/165)) ([730e22e](https://github.com/Frikanalen/django-api/commit/730e22e82799e8db43a185a918202cc60c288b7b))
* **organization:** finish registration: required orgnr, no phone numbers, scanned affidavit queue ([#164](https://github.com/Frikanalen/django-api/issues/164)) ([865f533](https://github.com/Frikanalen/django-api/commit/865f533c2a96242e6c137d3a62ed76a5d921a0ff))
* **organization:** invite by link and QR code, not only by e-mail ([#173](https://github.com/Frikanalen/django-api/issues/173)) ([41c9b9b](https://github.com/Frikanalen/django-api/commit/41c9b9be2e7c48df1898d1366e2a23637fd4c1f7))
* **organization:** members API with invitations: the editor invites and removes, members can leave ([#167](https://github.com/Frikanalen/django-api/issues/167)) ([1a0e545](https://github.com/Frikanalen/django-api/commit/1a0e5458a2f60f85805bef6a7c6cfcf3c6c0c927))
* **programming:** new uploads air about twice a week in the jukebox ([#176](https://github.com/Frikanalen/django-api/issues/176)) ([0754734](https://github.com/Frikanalen/django-api/commit/07547342d7930c6772f6444b5670765a42b2c249))
* **video:** administrative removal flag (is_banned) ([#174](https://github.com/Frikanalen/django-api/issues/174)) ([5c47e48](https://github.com/Frikanalen/django-api/commit/5c47e48fc326f2e5f66a79d76e9e7b9c35e3cb06))
* **video:** categories are optional when a video is created ([#168](https://github.com/Frikanalen/django-api/issues/168)) ([4813b04](https://github.com/Frikanalen/django-api/commit/4813b04130b899b58499c1de6866be85536c2e35))


### Bug Fixes

* **admin:** show the whole two-factor message on the admin login ([#172](https://github.com/Frikanalen/django-api/issues/172)) ([1e4a6fc](https://github.com/Frikanalen/django-api/commit/1e4a6fcf977f4793bf6230404ca0d17161d4929c))
* **dashboard:** sortable latency columns in the endpoint breakdown ([#171](https://github.com/Frikanalen/django-api/issues/171)) ([c218086](https://github.com/Frikanalen/django-api/commit/c218086671735e155cfc507da8a2d72edf0a3281))
* **programming:** jukebox draws on all member videos, strongly favouring new ones ([#175](https://github.com/Frikanalen/django-api/issues/175)) ([8d3496a](https://github.com/Frikanalen/django-api/commit/8d3496a3f16b7bd192ce55fad86699ff28adf7a1))


### Performance Improvements

* **grants:** list grants in a fixed number of queries ([#170](https://github.com/Frikanalen/django-api/issues/170)) ([c23a988](https://github.com/Frikanalen/django-api/commit/c23a9885b84f9a69b98b0ec966ec71decc3d982e))

## [3.11.0](https://github.com/Frikanalen/django-api/compare/v3.10.0...v3.11.0) (2026-11-19)


### Features

* **grants:** a public read of whose airtime a day is ([#160](https://github.com/Frikanalen/django-api/issues/160)) ([ddd4ab8](https://github.com/Frikanalen/django-api/commit/ddd4ab854bfd1dc41addf191219aa20215acf152))
* **stortinget:** a keeper that follows Stortinget's sittings on air ([#157](https://github.com/Frikanalen/django-api/issues/157)) ([06ce195](https://github.com/Frikanalen/django-api/commit/06ce195429fdccaed71f68638619b32fba363f5e))


### Bug Fixes

* **chart:** pin nginx to 1.30.7-alpine (nginx2root CVEs) ([#161](https://github.com/Frikanalen/django-api/issues/161)) ([c56e42b](https://github.com/Frikanalen/django-api/commit/c56e42b80dc9ae095e48740c29534732791b3614))
* **playout-events:** the event hub pings itself through Postgres every 30 s and reconnects with a resync when it goes deaf. ([06ce195](https://github.com/Frikanalen/django-api/commit/06ce195429fdccaed71f68638619b32fba363f5e))

## [3.10.0](https://github.com/Frikanalen/django-api/compare/v3.9.0...v3.10.0) (2026-11-17)


### Features

* **live:** a live source can move the channel logo clear of its own graphics ([#154](https://github.com/Frikanalen/django-api/issues/154)) ([71c647e](https://github.com/Frikanalen/django-api/commit/71c647e2e631a5db1410a0cdbed5038bacd08cd9))
* **live:** Stortinget's own logo layout replaces the corner positions ([#155](https://github.com/Frikanalen/django-api/issues/155)) ([094682d](https://github.com/Frikanalen/django-api/commit/094682d7c6366478e011f2f8860eef4f759c668c))
* **video:** announce a live programme's coming airings as liveAirings ([#151](https://github.com/Frikanalen/django-api/issues/151)) ([fcb018d](https://github.com/Frikanalen/django-api/commit/fcb018de96028e91d98a40299636d8f268e623b5))


### Bug Fixes

* **chart:** default image tag to v&lt;Chart.Version&gt; ([#156](https://github.com/Frikanalen/django-api/issues/156)) ([778c7d2](https://github.com/Frikanalen/django-api/commit/778c7d213986153ec318affb6641425759ddac4b))
* **mediamtx:** let the loopback preview converter read originals over SRT ([#153](https://github.com/Frikanalen/django-api/issues/153)) ([adacddb](https://github.com/Frikanalen/django-api/commit/adacddb9e46c1c979346217bc4349db8b7f6e74c))

## [3.9.0](https://github.com/Frikanalen/django-api/compare/v3.8.0...v3.9.0) (2026-11-16)


### Features

* **scheduling:** staff can put HTML graphics such as the infographics on air ([#149](https://github.com/Frikanalen/django-api/issues/149)) ([fa61de0](https://github.com/Frikanalen/django-api/commit/fa61de0436f38b9fbd73e3fa02b8eb25908fb0b0))

## [3.8.0](https://github.com/Frikanalen/django-api/compare/v3.7.0...v3.8.0) (2026-11-16)


### Features

* **grants:** running edits from the week page: start now, cut on cancel, move the start ([#148](https://github.com/Frikanalen/django-api/issues/148)) ([6caa5fa](https://github.com/Frikanalen/django-api/commit/6caa5fabc510859cad5654bae88b1e2f80c42884))
* **scheduling:** the database keeps a grant's rows inside its window ([#146](https://github.com/Frikanalen/django-api/issues/146)) ([cdf083d](https://github.com/Frikanalen/django-api/commit/cdf083d205e9f571f626687dd9f4def9f9b38243))

## [3.7.0](https://github.com/Frikanalen/django-api/compare/v3.6.0...v3.7.0) (2026-11-16)


### Features

* **grants:** let staff take the programme on air off the air ([#144](https://github.com/Frikanalen/django-api/issues/144)) ([7d84e93](https://github.com/Frikanalen/django-api/commit/7d84e938bc5688d57ef8177b99b4fa21f493e30d))

## [3.6.0](https://github.com/Frikanalen/django-api/compare/v3.5.0...v3.6.0) (2026-11-16)


### Features

* **grants:** let staff edit and shorten a grant while it is on air ([#142](https://github.com/Frikanalen/django-api/issues/142)) ([14d7443](https://github.com/Frikanalen/django-api/commit/14d744333f18ea5df4c6a7b6bdd2a790a2521554))

## [3.5.0](https://github.com/Frikanalen/django-api/compare/v3.4.0...v3.5.0) (2026-11-16)


### Features

* **grants:** space between programmes, and text posters in the list ([e52bfb2](https://github.com/Frikanalen/django-api/commit/e52bfb2f79940acae9732eae7477c0f3e6ea5279))
* **mediamtx:** let playout read and the pull relay publish over SRT ([#141](https://github.com/Frikanalen/django-api/issues/141)) ([7a5a29f](https://github.com/Frikanalen/django-api/commit/7a5a29fad4bd1b2a89a15c4244935ef54fd584cf))
* **news:** bulletins for the screen, paged like a text poster ([79c09e5](https://github.com/Frikanalen/django-api/commit/79c09e5b15508776046373b8ccdcca93ad5a2e85))
* **news:** bulletins for the screen, paged like a text poster ([50a0359](https://github.com/Frikanalen/django-api/commit/50a035934fd9c6b7f744187f363d0b3e29af4440))
* **posters:** standard and notice templates, slides, reading-time minimum ([fddd9f1](https://github.com/Frikanalen/django-api/commit/fddd9f1d0bf78baee9244cc18ea4a6cfb6e9ee9e))


### Bug Fixes

* **programming:** recipes only schedule imported videos ([#140](https://github.com/Frikanalen/django-api/issues/140)) ([aaa9ff3](https://github.com/Frikanalen/django-api/commit/aaa9ff37702aaedb0ee6c1533492afa241dc50bd))
* **schedule:** a poster's template is a plain string to playout ([696d4b2](https://github.com/Frikanalen/django-api/commit/696d4b22954742ab57fb2ebed7def74c65ffcece))
* **schedule:** poster is optional in the schedule schema, for playout either way round ([86ccc4f](https://github.com/Frikanalen/django-api/commit/86ccc4fa05c2dc3be0102d3e950b81e9e6beb301))

## [3.4.0](https://github.com/Frikanalen/django-api/compare/v3.3.1...v3.4.0) (2026-11-14)


### Features

* **grants:** staff create a grant with its videos already in it ([#136](https://github.com/Frikanalen/django-api/issues/136)) ([950cbe2](https://github.com/Frikanalen/django-api/commit/950cbe22c49c856549cd1d2ef3cdf03577655379))


### Bug Fixes

* **schedule:** clear the page cache when a staff entry's is_live flips ([#134](https://github.com/Frikanalen/django-api/issues/134)) ([a22b114](https://github.com/Frikanalen/django-api/commit/a22b1147b328677798467dde716285c77ae26ac7))

## [3.3.1](https://github.com/Frikanalen/django-api/compare/v3.3.0...v3.3.1) (2026-11-13)


### Bug Fixes

* **grants:** a lock-exempt grant past its deadline goes on the schedule at once ([#132](https://github.com/Frikanalen/django-api/issues/132)) ([bda9740](https://github.com/Frikanalen/django-api/commit/bda97400efdd0977d0868b03a52ec96118e8afd0))

## [3.3.0](https://github.com/Frikanalen/django-api/compare/v3.2.0...v3.3.0) (2026-11-13)


### Features

* **grants:** airtime given directly can be set up at once ([#130](https://github.com/Frikanalen/django-api/issues/130)) ([37553e4](https://github.com/Frikanalen/django-api/commit/37553e4a46f743bee46a91dccbb8ccd4fe4f5285))

## [3.2.0](https://github.com/Frikanalen/django-api/compare/v3.1.0...v3.2.0) (2026-11-13)


### Features

* **auth:** apply Django's password validators at sign-up and profile change ([#118](https://github.com/Frikanalen/django-api/issues/118)) ([fb17740](https://github.com/Frikanalen/django-api/commit/fb1774038054c289762b8ccf03477ceb3b39d0a2))
* **auth:** change password with the current one, POST /api/user/password ([#119](https://github.com/Frikanalen/django-api/issues/119)) ([3dc98a3](https://github.com/Frikanalen/django-api/commit/3dc98a3b0d4b0eb9f61964a3a35f09da8757346b))
* **auth:** optional two-factor authentication with an authenticator app ([#125](https://github.com/Frikanalen/django-api/issues/125)) ([fc3d33c](https://github.com/Frikanalen/django-api/commit/fc3d33c5f0e7ee83032f3893b79321ad6e05cd3c))
* **auth:** passkeys behind PASSKEYS_ENABLED; logo for authenticator apps ([#129](https://github.com/Frikanalen/django-api/issues/129)) ([dec8497](https://github.com/Frikanalen/django-api/commit/dec849764fe62a3f10f7b8af587dfd6ef2cd8638))
* **auth:** passkeys, security keys and several two-factor methods ([#128](https://github.com/Frikanalen/django-api/issues/128)) ([189e5bb](https://github.com/Frikanalen/django-api/commit/189e5bbb5a7e859761c21c1875caee7d7b110bbe))
* **auth:** password reset by email ([#117](https://github.com/Frikanalen/django-api/issues/117)) ([ddba5f5](https://github.com/Frikanalen/django-api/commit/ddba5f591e68844ea0a2e407eef8486e99e45166))
* **auth:** refuse breached passwords (HIBP), require 10 characters ([#123](https://github.com/Frikanalen/django-api/issues/123)) ([cba4dd4](https://github.com/Frikanalen/django-api/commit/cba4dd4e7d5fb6d197f556861b776906eaf5f4fc))
* **email:** configure email from env, never mail errors ([#114](https://github.com/Frikanalen/django-api/issues/114)) ([477a5da](https://github.com/Frikanalen/django-api/commit/477a5dab1765792857cbe554377e3d6f2fcd27a7))
* **live:** signal report, programme return and a lifecycle for live sources ([#113](https://github.com/Frikanalen/django-api/issues/113)) ([d374457](https://github.com/Frikanalen/django-api/commit/d374457699bf440733e6f8a57d2b74d0a4af262f))
* **organization:** include vedtektsfestet formål in the Brreg lookup ([#127](https://github.com/Frikanalen/django-api/issues/127)) ([fddcfa6](https://github.com/Frikanalen/django-api/commit/fddcfa63976cce70af77a89c8cd4c8fff6a0bb63))
* **organization:** look up organisasjonsnummer in Enhetsregisteret ([#122](https://github.com/Frikanalen/django-api/issues/122)) ([de29465](https://github.com/Frikanalen/django-api/commit/de29465225ce94c8cff1379954dc378a3a222392))
* **scheduling:** pinned items, premiere-then-archive default, series slots, late refresh ([#121](https://github.com/Frikanalen/django-api/issues/121)) ([6ee4c58](https://github.com/Frikanalen/django-api/commit/6ee4c58cf96e26c1f2bd0d8ec679fc7fd0c732fc))
* **video:** add the hls file variant for HLS playlists over the DASH media ([#126](https://github.com/Frikanalen/django-api/issues/126)) ([05bbcbf](https://github.com/Frikanalen/django-api/commit/05bbcbfb8e2a4c92bbe0438a62844f76236285da))


### Bug Fixes

* run gunicorn with threads ([#116](https://github.com/Frikanalen/django-api/issues/116)) ([b13288d](https://github.com/Frikanalen/django-api/commit/b13288d699cba2a359c3dc9f1647d2531a52e7ad))


### Performance Improvements

* **api:** fetch related rows up front in the video and organization lists ([#120](https://github.com/Frikanalen/django-api/issues/120)) ([0de0ba8](https://github.com/Frikanalen/django-api/commit/0de0ba8c00b10c4855e6ec06aa18fab502683baa))

## [3.1.0](https://github.com/Frikanalen/django-api/compare/v3.0.0...v3.1.0) (2026-11-13)


### Features

* **live:** pulled live sources ([#104](https://github.com/Frikanalen/django-api/issues/104)) ([bb09fb6](https://github.com/Frikanalen/django-api/commit/bb09fb6e31a1d0e7dca253898b382d05d8707b42))
* **organization:** suspend rogue members with is_rogue ([#108](https://github.com/Frikanalen/django-api/issues/108)) ([50f32ce](https://github.com/Frikanalen/django-api/commit/50f32ce3e8589bd244664a5d54ec115ad59c8a09))
* **scheduling:** airtime and late-change requests, staff decisions over the API ([#111](https://github.com/Frikanalen/django-api/issues/111)) ([129993a](https://github.com/Frikanalen/django-api/commit/129993a6fe015107cda02919d6cd2607e3f83e51))
* **scheduling:** jukebox slots over the API ([#112](https://github.com/Frikanalen/django-api/issues/112)) ([b225167](https://github.com/Frikanalen/django-api/commit/b22516766d0a961bd7c9dd39c6ffe17691119dce))
* **scheduling:** staff create, move and delete recurring slots ([#110](https://github.com/Frikanalen/django-api/issues/110)) ([d66da60](https://github.com/Frikanalen/django-api/commit/d66da6049414d0ed3adb8f44fbb407f83cb6433e))


### Bug Fixes

* **deps:** upgrade dependencies, drop unused python-dateutil ([#107](https://github.com/Frikanalen/django-api/issues/107)) ([7a6995d](https://github.com/Frikanalen/django-api/commit/7a6995da3b91431ac6bf7342e137f13811f59f5a))
* **ingest:** clear a failed job's error code when it is re-queued ([#106](https://github.com/Frikanalen/django-api/issues/106)) ([43e379e](https://github.com/Frikanalen/django-api/commit/43e379e6c530e6a8178ca983f73d4cb2d7adaf47))
* **scheduling:** issue and compile nothing for suspended members ([#109](https://github.com/Frikanalen/django-api/issues/109)) ([4e24310](https://github.com/Frikanalen/django-api/commit/4e243104d91dabdf1278bb42a70dfd287fdace2e))

## [3.0.0](https://github.com/Frikanalen/django-api/compare/v2.1.0...v3.0.0) (2026-11-11)


### ⚠ BREAKING CHANGES

* **chart:** the chart no longer creates a database. Deployments that still relied on the chart's Kubegres must provide their own Postgres and put its URL in the database.secret Secret.
* members can no longer write /api/scheduleitems; weekly-slot endpoints are renamed to recurring-slot ones.

### Features

* airtime grants replace member scheduling ([#97](https://github.com/Frikanalen/django-api/issues/97)) ([3aac60f](https://github.com/Frikanalen/django-api/commit/3aac60f4f12cf71255e408881746a4f4875ef216))
* **chart:** two replicas of django and django-events, spread across nodes, behind PDBs ([#95](https://github.com/Frikanalen/django-api/issues/95)) ([ec061e4](https://github.com/Frikanalen/django-api/commit/ec061e4566a8aa4c21362ef1a1a671d7b33e81d2))


### Bug Fixes

* **chart:** give job pods their own label so the django PDB and Service skip them ([#98](https://github.com/Frikanalen/django-api/issues/98)) ([fe702f7](https://github.com/Frikanalen/django-api/commit/fe702f7ac3579ac8d11cf38a10760ff9103bc74a))


### Miscellaneous Chores

* **chart:** stop rendering the Kubegres database ([#103](https://github.com/Frikanalen/django-api/issues/103)) ([10541e8](https://github.com/Frikanalen/django-api/commit/10541e8a9198aa0f32e10343110c0d83fc00b055))

## [2.1.0](https://github.com/Frikanalen/django-api/compare/v2.0.0...v2.1.0) (2026-11-08)


### Features

* move from frikanalen.no to frikanalen.tv ([#92](https://github.com/Frikanalen/django-api/issues/92)) ([eae19ae](https://github.com/Frikanalen/django-api/commit/eae19aef1f8cf1e806ce6f3949f88f6d99ffec6e))

## [2.0.0](https://github.com/Frikanalen/django-api/compare/v1.0.0...v2.0.0) (2026-10-30)


### ⚠ BREAKING CHANGES

* **api:** Video payloads no longer include ogvUrl or largeThumbnailUrl. Read files.theora.url and files.largeThumb.url from the files map instead; both keys are absent when the file does not exist, where the old fields returned null and /static/default_large_thumbnail.png respectively.

### Features

* add a playout reader credential for every enabled source ([#84](https://github.com/Frikanalen/django-api/issues/84)) ([8c9df5c](https://github.com/Frikanalen/django-api/commit/8c9df5c156020a8fdd7f800b394942a3aa9f37df))
* Add live transmission data models ([#79](https://github.com/Frikanalen/django-api/issues/79)) ([dd581c6](https://github.com/Frikanalen/django-api/commit/dd581c6bd945cd9c30f64b19590c3c155645144b))
* **api:** drop ogvUrl and largeThumbnailUrl, prune dead URL helpers ([#77](https://github.com/Frikanalen/django-api/issues/77)) ([346acc5](https://github.com/Frikanalen/django-api/commit/346acc5e6e79eef7179b279478be647794955db4))
* book live transmissions in admin and expose schedule metadata ([#80](https://github.com/Frikanalen/django-api/issues/80)) ([30f6202](https://github.com/Frikanalen/django-api/commit/30f620263be36534a78815195f2bea60cf4f9702))
* export Web Presenter stream config ([#91](https://github.com/Frikanalen/django-api/issues/91)) ([c3ee285](https://github.com/Frikanalen/django-api/commit/c3ee2857a887647db0d1755d748705b8a11757b6))
* let MediaMTX's own on-demand converter make Opus previews ([#90](https://github.com/Frikanalen/django-api/issues/90)) ([788a6b9](https://github.com/Frikanalen/django-api/commit/788a6b9ff30a1959c20c77b526b0407bbba312cd))
* let organization members preview their live feed over WHEP ([#83](https://github.com/Frikanalen/django-api/issues/83)) ([5550f65](https://github.com/Frikanalen/django-api/commit/5550f659256f8e93602198f693354f1c39713eff))
* MediaMTX stream credentials and Django authentication callback ([#81](https://github.com/Frikanalen/django-api/issues/81)) ([fd30372](https://github.com/Frikanalen/django-api/commit/fd303721e55a9f87ea3bf7b79575f00194f6efe3))
* **playout:** push schedule changes over /api/playout/events ([#87](https://github.com/Frikanalen/django-api/issues/87)) ([78f59da](https://github.com/Frikanalen/django-api/commit/78f59daef5cd670113962b9b90eacb0a48cd82fc))
* provision playout's reader credential from a management command ([#85](https://github.com/Frikanalen/django-api/issues/85)) ([4166676](https://github.com/Frikanalen/django-api/commit/41666760d98f9b4c418026399164bc11f2e62e94))
* **video:** add dash_preview variant ([#75](https://github.com/Frikanalen/django-api/issues/75)) ([ea176e7](https://github.com/Frikanalen/django-api/commit/ea176e7da777e0ef266fc937a6a4f2ebd08058be))


### Bug Fixes

* **cache:** share the page cache and clear it when the schedule changes ([#86](https://github.com/Frikanalen/django-api/issues/86)) ([ee5fbb1](https://github.com/Frikanalen/django-api/commit/ee5fbb1c2c669a71c3a10edd7d1050db2a6957ef))

## [1.0.0](https://github.com/Frikanalen/django-api/compare/v0.2.0...v1.0.0) (2026-08-27)


### ⚠ BREAKING CHANGES

* **api:** Video and schedule APIs no longer expose or accept the header field. Clients must use description instead.
* **schedule:** /api/scheduling/policy publishes each weekly slot's source under `source`, not `purpose`. The object inside is unchanged. Frikanalen/frontend#48 moves the only known client; the two land together.
* **schedule:** rename SchedulePurpose to WeeklySlotSource ([#63](https://github.com/Frikanalen/django-api/issues/63))
* **api:** /api, /api/csrf, /api/videos, /api/videofiles, /api/organization, /api/asrun, /api/categories, and /api/scheduleitems no longer redirect from their old trailing-slash form. APPEND_SLASH only adds a missing slash, it never strips one, so clients posting to the old paths will get a 404 rather than a redirect - this matters because DRF's APPEND_SLASH redirect isn't safe for non-GET requests with bodies anyway. Detail routes (e.g. /api/videos/{pk}) and non-API routes (admin, login, agenda) are unaffected.
* **api:** GET /api/jukebox_csv returns 404, and the endpoint index at GET /api/ no longer lists it.
* **api:** editor_msisdn now returns null instead of "" for an editor whose phone number is blank, and null instead of a formatted string for numbers that libphonenumber considers invalid.

### Features

* Add series support ([#60](https://github.com/Frikanalen/django-api/issues/60)) ([127a70a](https://github.com/Frikanalen/django-api/commit/127a70aeeaa5da8486c82645a36fef2ee6ea9b39))
* **api:** add weekly slot request workflows ([#74](https://github.com/Frikanalen/django-api/issues/74)) ([b993efd](https://github.com/Frikanalen/django-api/commit/b993efd6ef42e1fb2badd1c4c3ed012f2ba62551))
* **api:** enforce the schedule freeze; member picks displace fillers ([5fab7d1](https://github.com/Frikanalen/django-api/commit/5fab7d17407868b4dbd520a0b4ed516bb7910b90))
* **api:** expose the scheduling policy and displaceability to clients ([5fab7d1](https://github.com/Frikanalen/django-api/commit/5fab7d17407868b4dbd520a0b4ed516bb7910b90))
* **api:** hide organizations that have no ansvarlig redaktor ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** publish the schedule as NorDig TV-Anytime metadata ([#56](https://github.com/Frikanalen/django-api/issues/56)) ([bf3f2a0](https://github.com/Frikanalen/django-api/commit/bf3f2a0372caf93945355e37c203f2797a81c600))
* **api:** remove deprecated video header ([#72](https://github.com/Frikanalen/django-api/issues/72)) ([e08c01d](https://github.com/Frikanalen/django-api/commit/e08c01da660d41aa3c0b869b3d4f42f2806a8647))
* **api:** return MIME metadata with video files ([4a13c1f](https://github.com/Frikanalen/django-api/commit/4a13c1fb2a0094c09456778e6d1819fb9209c212))
* **api:** scope free-text video search to a named organization ([#53](https://github.com/Frikanalen/django-api/issues/53)) ([dedbea5](https://github.com/Frikanalen/django-api/commit/dedbea5e962b99aa9d9cf71f1a7c57ab48f593cb))
* **chart:** bundle the ServiceMonitor and Grafana dashboard ([8a11fa2](https://github.com/Frikanalen/django-api/commit/8a11fa26d15a74bab1d7f70cf90b30e25f2b1344))
* Config pre-commit to run ruff format and ruff check --fix ([#38](https://github.com/Frikanalen/django-api/issues/38)) ([9d9279e](https://github.com/Frikanalen/django-api/commit/9d9279eb74528b710a2fa32e446eb9249d0a1158))
* expose Prometheus metrics at /metrics ([#66](https://github.com/Frikanalen/django-api/issues/66)) ([1438c2a](https://github.com/Frikanalen/django-api/commit/1438c2a329289bd29cf4f2964df3209645a6a42d))
* **ingest:** claimable ingest jobs, and a record of what produced each file ([#69](https://github.com/Frikanalen/django-api/issues/69)) ([95542f1](https://github.com/Frikanalen/django-api/commit/95542f191d953d642a355b8ceef9547bdd89252d))
* **ingest:** report ingest state back to the uploader ([882a36f](https://github.com/Frikanalen/django-api/commit/882a36fb6e37c3cf9515406e6fb89469da2bad34))
* **jukebox:** weighted filler selection with scheduling rules ([5fab7d1](https://github.com/Frikanalen/django-api/commit/5fab7d17407868b4dbd520a0b4ed516bb7910b90))
* **models:** video and videofile timestamps are no longer nullable ([c7f94cd](https://github.com/Frikanalen/django-api/commit/c7f94cd3746f3c3d95258c076c7fdef8b5211e7f))
* **schedule:** draft slots and jukebox through the open week ([5fab7d1](https://github.com/Frikanalen/django-api/commit/5fab7d17407868b4dbd520a0b4ed516bb7910b90))
* **schedule:** expose recurring weekly slots ([#58](https://github.com/Frikanalen/django-api/issues/58)) ([6f426f5](https://github.com/Frikanalen/django-api/commit/6f426f50dc5ac70d39e8650fc50de5e2410c25de))
* **schedule:** one policy module for the broadcast-week lifecycle ([5fab7d1](https://github.com/Frikanalen/django-api/commit/5fab7d17407868b4dbd520a0b4ed516bb7910b90))
* **schedule:** publish the weekly slot's source as `source` ([#65](https://github.com/Frikanalen/django-api/issues/65)) ([c8b1482](https://github.com/Frikanalen/django-api/commit/c8b14822f1cd9f6cfc87b5cb9abcab240c6f849d))
* **schedule:** slot placements carry provenance and stay fresh ([#26](https://github.com/Frikanalen/django-api/issues/26)) ([5030d20](https://github.com/Frikanalen/django-api/commit/5030d20b652ceee0addaa74912269b33f7b92385))
* **schedule:** support frontend planning and unify drafting ([#57](https://github.com/Frikanalen/django-api/issues/57)) ([0b7f326](https://github.com/Frikanalen/django-api/commit/0b7f326d6f8a4483484760c25a27cdbc9dfbf4e1))
* **settings:** read FK_UPLOAD_URL from the environment ([893de4b](https://github.com/Frikanalen/django-api/commit/893de4bae13be3c6c0a00d0ea382cc469760bf53))
* verify video upload tokens ([8220871](https://github.com/Frikanalen/django-api/commit/822087192a019549bd31d46dbe7325028d9dce3a))
* **video:** add a dash file format ([#43](https://github.com/Frikanalen/django-api/issues/43)) ([087f34c](https://github.com/Frikanalen/django-api/commit/087f34c5f1130352e74c1e03586c8fd884dc227b))
* **video:** search video and organization names with Postgres full-text search ([#46](https://github.com/Frikanalen/django-api/issues/46)) ([d9133ab](https://github.com/Frikanalen/django-api/commit/d9133ab7fe09420836868431eb6a8221bf7e6771))


### Bug Fixes

* **admin:** name the renamed variant column in the video file inline ([#54](https://github.com/Frikanalen/django-api/issues/54)) ([858e303](https://github.com/Frikanalen/django-api/commit/858e3033a071d66e778ebdb0d11f56d10ec1c36f))
* **agenda:** repair the members' video list, which 500s on every request ([c7f94cd](https://github.com/Frikanalen/django-api/commit/c7f94cd3746f3c3d95258c076c7fdef8b5211e7f))
* **api:** anonymize accounts on delete instead of 500ing ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** consistent error shape when organization inference fails ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** hash passwords submitted to the profile endpoint ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** jukebox CSV honors proper_import like the schedule filler ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** registration no longer collects date_of_birth ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** require organization membership to create org-owned objects ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** return null for an editor with no usable phone number ([ccfcbbc](https://github.com/Frikanalen/django-api/commit/ccfcbbc9ef36b89bf9f97c5c75072e82caa858e8))
* **api:** silence OpenAPI schema warnings ([7240281](https://github.com/Frikanalen/django-api/commit/72402812b06e87742235b826a90904662bf4fda0))
* **api:** stop accepting creator attribution from the client ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **api:** type urlpatterns as patterns and resolvers ([c7f94cd](https://github.com/Frikanalen/django-api/commit/c7f94cd3746f3c3d95258c076c7fdef8b5211e7f))
* **auth:** authorize editors on organization objects ([2ce1034](https://github.com/Frikanalen/django-api/commit/2ce1034602490ed6b3a07cbe4ac2b256a3996184))
* **auth:** require approval before scheduling broadcasts ([64d18df](https://github.com/Frikanalen/django-api/commit/64d18df222657c6f7dc8296f68f45c64da8e1bed))
* bar negative durations at the database ([1a27c72](https://github.com/Frikanalen/django-api/commit/1a27c7288a10b9639402c15dd68627e379cf019f))
* **cache:** serve the page cache to the public, never to a logged-in caller ([f42c31f](https://github.com/Frikanalen/django-api/commit/f42c31f74b337f5b0a906ee884f599e6e3786477))
* **chart:** wire FK_MEDIA_URLPREFIX through to the container ([#39](https://github.com/Frikanalen/django-api/issues/39)) ([b969cc2](https://github.com/Frikanalen/django-api/commit/b969cc2c2f6fc37bdbeec8ad8d40c46b215a707a))
* **ci:** let release-please read its config so the chart version tracks releases ([784cb43](https://github.com/Frikanalen/django-api/commit/784cb43d7e7f679941d7e34ce4377ca0221da18b))
* **ci:** track uv.lock's self-version through release-please ([a47649b](https://github.com/Frikanalen/django-api/commit/a47649b70534561f2788a1813ca9260b14bc1da4))
* close the security holes and correctness bugs pinned by the test rebuild ([#23](https://github.com/Frikanalen/django-api/issues/23)) ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **config:** fix STATIC_URL after trailing slash gone ([2e1daed](https://github.com/Frikanalen/django-api/commit/2e1daed9ac882afafb4fe03a3bd555b9adc18413))
* **fk:** enforce videofile and file-format uniqueness in the schema ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **fk:** let a WeeklySlot air on its own weekday while still ahead ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **fk:** medium thumbnail lookup uses the med_thumb format name ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* grant CREATE on public schema to django db user ([ef38760](https://github.com/Frikanalen/django-api/commit/ef38760d93d0c1b37e4fd0b55602dbcaacf36e21))
* **jukebox:** re-check each placement's airtime just before saving ([5fab7d1](https://github.com/Frikanalen/django-api/commit/5fab7d17407868b4dbd520a0b4ed516bb7910b90))
* **logging:** use module loggers and lazy formatting ([ccfcbbc](https://github.com/Frikanalen/django-api/commit/ccfcbbc9ef36b89bf9f97c5c75072e82caa858e8))
* narrow raised exceptions and argument order ([ccfcbbc](https://github.com/Frikanalen/django-api/commit/ccfcbbc9ef36b89bf9f97c5c75072e82caa858e8))
* **news:** stop serving unpublished bulletins to the public ([b93a560](https://github.com/Frikanalen/django-api/commit/b93a56089e0e1e6248aeed80fe2cb109aae856eb))
* **schedule:** derive next_date from Django's timezone ([ccfcbbc](https://github.com/Frikanalen/django-api/commit/ccfcbbc9ef36b89bf9f97c5c75072e82caa858e8))
* **schedule:** one definition of occupied airtime ([1a27c72](https://github.com/Frikanalen/django-api/commit/1a27c7288a10b9639402c15dd68627e379cf019f))
* **schedule:** report an end time for zero-length items and moved ones ([#52](https://github.com/Frikanalen/django-api/issues/52)) ([9d9727f](https://github.com/Frikanalen/django-api/commit/9d9727f6812f9b98e8fb4ac36dd17878cd398a9c))
* **scheduling:** days is fractional, not whole ([c7f94cd](https://github.com/Frikanalen/django-api/commit/c7f94cd3746f3c3d95258c076c7fdef8b5211e7f))
* **scheduling:** the `latest` strategy picked by a nullable field ([bc69e7b](https://github.com/Frikanalen/django-api/commit/bc69e7bb8369395cffb142eb47989dc3dc08f8b1))
* stop the jukebox filler dying on a pool it cannot schedule from ([1a27c72](https://github.com/Frikanalen/django-api/commit/1a27c7288a10b9639402c15dd68627e379cf019f))
* **typings:** repair the environ stub and put it on mypy's path ([c7f94cd](https://github.com/Frikanalen/django-api/commit/c7f94cd3746f3c3d95258c076c7fdef8b5211e7f))
* **typings:** stub django-phonenumber-field ([c7f94cd](https://github.com/Frikanalen/django-api/commit/c7f94cd3746f3c3d95258c076c7fdef8b5211e7f))
* **video:** add webm_med to VideoFileVariant ([#45](https://github.com/Frikanalen/django-api/issues/45)) ([da06546](https://github.com/Frikanalen/django-api/commit/da06546a233eabd6341a10c96df5abe560535752))


### Performance Improvements

* **schedule:** index the schedule read paths and match airtime as a range ([#50](https://github.com/Frikanalen/django-api/issues/50)) ([6823705](https://github.com/Frikanalen/django-api/commit/68237058156bf3827242c5c41cf84149b947dba1))


### Dependencies

* update lockfile ([a616d56](https://github.com/Frikanalen/django-api/commit/a616d565f54bfa52dde4c797362e6baf4418b6f3))


### Documentation

* **api:** expose video file variants in OpenAPI ([e356f35](https://github.com/Frikanalen/django-api/commit/e356f352eaba3edc7e0ac91c17e78efbf1b9d3c8))
* **api:** list every endpoint from the API root ([#64](https://github.com/Frikanalen/django-api/issues/64)) ([7147603](https://github.com/Frikanalen/django-api/commit/71476035db1996b507051678f7cc1b77950f08f5))
* **api:** stop documenting a query parameter that does not exist ([c7f94cd](https://github.com/Frikanalen/django-api/commit/c7f94cd3746f3c3d95258c076c7fdef8b5211e7f))


### Miscellaneous Chores

* release 1.0.0 ([6fb43d3](https://github.com/Frikanalen/django-api/commit/6fb43d3c244ddee806178a213511a3908c913d2d))


### Code Refactoring

* **api:** drop trailing slashes from API routes ([#47](https://github.com/Frikanalen/django-api/issues/47)) ([cb1cd27](https://github.com/Frikanalen/django-api/commit/cb1cd2767dc4a75e9689e847a7b644f0dfddf701))
* **api:** store a video file's kind as an enum named variant ([#44](https://github.com/Frikanalen/django-api/issues/44)) ([82d85e0](https://github.com/Frikanalen/django-api/commit/82d85e052cb0071d75945d4b1d15c9121800ab35))
* **schedule:** rename SchedulePurpose to WeeklySlotSource ([#63](https://github.com/Frikanalen/django-api/issues/63)) ([4479970](https://github.com/Frikanalen/django-api/commit/4479970526999a7a2c650fb70d374ea458b9c77f))

## [0.2.0](https://github.com/Frikanalen/django-api/compare/v0.1.3...v0.2.0) (2026-08-04)


### Features

* **schedule:** increase page size and improve schedule handling ([f212004](https://github.com/Frikanalen/django-api/commit/f21200454a0db11f65b16f2425139c119317b1dc))

## [0.1.3](https://github.com/Frikanalen/django-api/compare/v0.1.2...v0.1.3) (2026-01-09)


### Miscellaneous Chores

* release 0.1.3 ([4eb5730](https://github.com/Frikanalen/django-api/commit/4eb5730f2eb6693793049bf4c0119bececae06e6))

## [0.1.2](https://github.com/Frikanalen/django-api/compare/v0.1.1...v0.1.2) (2025-12-18)


### Bug Fixes

* **openapi:** do not apply extra format_suffixes to drf-spectacular ([8375c78](https://github.com/Frikanalen/django-api/commit/8375c78e26a23764781763b7be2be37da4a4d58d))
* **openapi:** strategic retreat from slug to int ([4e1705c](https://github.com/Frikanalen/django-api/commit/4e1705cd469437acb94c7097bba61491fce50a13))
* use PrimaryKeyRelatedField ([283455e](https://github.com/Frikanalen/django-api/commit/283455ea75421ce312e479b876dacbd70c029c79))


### Dependencies

* add mypy as dev dep ([e1f9e80](https://github.com/Frikanalen/django-api/commit/e1f9e80d74ea2a71614135f28c381a9113f20903))

## [0.1.1](https://github.com/Frikanalen/django-api/compare/v0.1.0...v0.1.1) (2025-05-31)


### Bug Fixes

* change pagination to enable last videos view ([ac543b1](https://github.com/Frikanalen/django-api/commit/ac543b1ac97cdf72c6dfdae273dd3e0fcbd65104))

## 0.1.0 (2025-05-31)


### Bug Fixes

* change pagination to enable last videos view ([ac543b1](https://github.com/Frikanalen/django-api/commit/ac543b1ac97cdf72c6dfdae273dd3e0fcbd65104))
