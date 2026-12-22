# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Added
- Quadratic fade curve
- Square-root fade curve
- Grey noise
### Changed
- Test system modified
- CLI interrupt bug fixed
- Skip fade-out when its duration rounds down to zero samples
## [1.0] - 2026-11-30
### Added
- Cosine fade curve
- `_create_fade_curve` function
- `Noise` class `__eq__` method
- `--info` CLI argument
### Changed
- `_apply_fade_in` function modified
- `_apply_fade_out` function modified
- `Python 3.15` added to `test.yml`
- Build system modified
- Test system modified
- `AUTHORS.md` updated
- Global random state pollution bug fixed
## [0.9] - 2026-09-23
### Added
- Violet noise
- `fade_type` parameter
- `--fade-type` argument
- `FadeType` enum
### Changed
- Exit message updated
- Validation system modified
- Test system modified
- `README.md` updated
## [0.8] - 2026-07-17
### Added
- `seed` parameter
- `--seed` argument
### Changed
- Validation system modified
- `generate_noise` function modified
- `Noise` class `__repr__` method updated
- `README.md` updated
## [0.7] - 2026-06-13
### Added
- `Noise` class
### Changed
- Test system modified
- Dependencies structure modified
- `README.md` updated
## [0.6] - 2026-05-25
### Added
- Blue noise
- `ZenixError` class
- `ZenixValidationError` class
### Changed
- Error messages updated
- Test system modified
- `README.md` updated
## [0.5] - 2026-05-05
### Added
- `save_noise` function
- `--output` argument
### Changed
- Validation system modified
- Test system modified
- `README.md` updated
## [0.4] - 2026-04-26
### Added
- `fade_out` parameter
- `--fade-out` argument
### Changed
- `README.md` updated
- Test system modified
## [0.3] - 2026-04-21
### Added
- Input validation
- Logo
### Changed
- Test system modified
## [0.2] - 2026-04-13
### Added
- `--sample-rate` argument
### Changed
- `README.md` updated
- Test system modified
## [0.1] - 2026-04-03
### Added
- `generate_noise` function
- `play_noise` function
- White noise
- Pink noise
- Brown noise

[Unreleased]: https://github.com/sepandhaghighi/zenix/compare/v1.0...dev
[1.0]: https://github.com/sepandhaghighi/zenix/compare/v0.9...v1.0
[0.9]: https://github.com/sepandhaghighi/zenix/compare/v0.8...v0.9
[0.8]: https://github.com/sepandhaghighi/zenix/compare/v0.7...v0.8
[0.7]: https://github.com/sepandhaghighi/zenix/compare/v0.6...v0.7
[0.6]: https://github.com/sepandhaghighi/zenix/compare/v0.5...v0.6
[0.5]: https://github.com/sepandhaghighi/zenix/compare/v0.4...v0.5
[0.4]: https://github.com/sepandhaghighi/zenix/compare/v0.3...v0.4
[0.3]: https://github.com/sepandhaghighi/zenix/compare/v0.2...v0.3
[0.2]: https://github.com/sepandhaghighi/zenix/compare/v0.1...v0.2
[0.1]: https://github.com/sepandhaghighi/zenix/compare/815762c...v0.1



