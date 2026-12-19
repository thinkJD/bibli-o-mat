# Changelog

## Unreleased


### Features

* Add MCP server (`bibli-o-mat mcp`) with tools to list users, lent, renewable and due media, account info, and to renew due media
* Configure the data directory with `BIBLI_O_MAT_DATA_DIR`
* Send renew notifications via ntfy.sh (`NTFY_URL`) instead of Mailtrap email
* Migrate from Poetry to uv (PEP 621 `pyproject.toml`, hatchling build, `uv.lock`)
* Add Nix flake package and dev shell based on nixpkgs `buildPythonApplication`


### Bug Fixes

* **deps:** update requests to v2.34.2, typer to v0.29.5, tinydb to v4.9.0, rich to v15.0.0
* **deps:** add mcp v2.4.0
* **deps:** update pytest to v9.2.0, autopep8 to v2.3.2
* **docker:** build on python 3.14 with uv


### Documentation

* Add installation (Nix, uv, Docker) and MCP sections to README

## [0.3.0](https://github.com/thinkJD/bibli-o-mat/compare/v0.2.1...v0.3.0) (2026-12-19)


### Features

* Add automatic token refresh ([#46](https://github.com/thinkJD/bibli-o-mat/issues/46)) ([8232fd2](https://github.com/thinkJD/bibli-o-mat/commit/8232fd2782fdd87b91c39755eb7f8a4f27181aa2))
* add MCP server ([99a6f06](https://github.com/thinkJD/bibli-o-mat/commit/99a6f067a7fe0d3b21e565476421a6dd2b0e6039))
* switch notifications to ntfy.sh and migrate to uv ([547bd9a](https://github.com/thinkJD/bibli-o-mat/commit/547bd9ab358b1ae7b5943b7bf01cec7c4047b8f7))


### Bug Fixes

* **deps:** update dependency mailtrap to v2.0.1 ([#41](https://github.com/thinkJD/bibli-o-mat/issues/41)) ([4cd7e23](https://github.com/thinkJD/bibli-o-mat/commit/4cd7e23a6e8d7a2e9dd271336603b06c6d051c09))
* **deps:** update dependency requests to v2.31.0 ([#40](https://github.com/thinkJD/bibli-o-mat/issues/40)) ([51df553](https://github.com/thinkJD/bibli-o-mat/commit/51df55380d2729c523bb5c3c89eafa1f87f1f0b7))
* **deps:** update dependency rich to v13.4.2 ([#42](https://github.com/thinkJD/bibli-o-mat/issues/42)) ([d95afef](https://github.com/thinkJD/bibli-o-mat/commit/d95afef453106757065947debe65e71973b68a40))
* **deps:** update dependency tinydb to v4.8.0 ([#44](https://github.com/thinkJD/bibli-o-mat/issues/44)) ([955650f](https://github.com/thinkJD/bibli-o-mat/commit/955650f858bc8dcfc86633a4ce779612dad20b6c))

## [0.2.1](https://github.com/thinkJD/bibli-o-mat/compare/v0.2.0...v0.2.1) (2023-04-30)


### Bug Fixes

* Continue batch renew for each user in parameter list ([#33](https://github.com/thinkJD/bibli-o-mat/issues/33)) ([65c8ae5](https://github.com/thinkJD/bibli-o-mat/commit/65c8ae5a5f15173776ccbed3ab30f8f1ba072eca))

## [0.2.0](https://github.com/thinkJD/bibli-o-mat/compare/v0.1.1...v0.2.0) (2023-04-30)


### Features

* Support list of users for list-lent and renew ([#29](https://github.com/thinkJD/bibli-o-mat/issues/29)) ([ebfd22d](https://github.com/thinkJD/bibli-o-mat/commit/ebfd22d1eb1b9321cfe27323d13414899a8fd08d))
* Use dedicated dir for persistent data ([#19](https://github.com/thinkJD/bibli-o-mat/issues/19)) ([7e3c22e](https://github.com/thinkJD/bibli-o-mat/commit/7e3c22efdb56233252e4dbf8c91f42c8778e94e6))


### Bug Fixes

* **deps:** update dependency requests to v2.29.0 ([#26](https://github.com/thinkJD/bibli-o-mat/issues/26)) ([2225ba2](https://github.com/thinkJD/bibli-o-mat/commit/2225ba295316c111cd27c75e329997072f08bdfc))
* **deps:** update dependency rich to v13.3.5 ([#27](https://github.com/thinkJD/bibli-o-mat/issues/27)) ([9db0de6](https://github.com/thinkJD/bibli-o-mat/commit/9db0de67d167be985646a313e05bb75788f7014d))
* Renew due instead of renewable ([#31](https://github.com/thinkJD/bibli-o-mat/issues/31)) ([3f336bb](https://github.com/thinkJD/bibli-o-mat/commit/3f336bbcf23fe24ba077328b009b0b564aa609d9))
* Show new due date after renew ([#23](https://github.com/thinkJD/bibli-o-mat/issues/23)) ([89317a0](https://github.com/thinkJD/bibli-o-mat/commit/89317a05428791aaae1a772608970e78fd5b2309))


### Documentation

* Update README.md ([#25](https://github.com/thinkJD/bibli-o-mat/issues/25)) ([75e92dd](https://github.com/thinkJD/bibli-o-mat/commit/75e92dd58bf9e98f2daf823470e3a09118c396c4))

## [0.1.1](https://github.com/thinkJD/bibli-o-mat/compare/v0.1.0...v0.1.1) (2023-04-18)


### Bug Fixes

* user-add command ([#14](https://github.com/thinkJD/bibli-o-mat/issues/14)) ([53eada0](https://github.com/thinkJD/bibli-o-mat/commit/53eada09ce32b3b682e7373577d739f01ddf140d))

## 0.1.0 (2023-04-18)


### Features

* **deps:** Use poetry instead of pipenv ([d6ff15d](https://github.com/thinkJD/bibli-o-mat/commit/d6ff15d0ab2a969008fd4120b14d46de17349243))


### Documentation

* Add licence ([de39ec4](https://github.com/thinkJD/bibli-o-mat/commit/de39ec4b0f907f629779fe46aaf1f883da5f4bb6))
* Update readme ([b488775](https://github.com/thinkJD/bibli-o-mat/commit/b4887755c2d1ec4b63d4a23468c4fd6576099f0a))
