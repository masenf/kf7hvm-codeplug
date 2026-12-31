This directory contains subdirectories that will be built into
codeplug import files by `tox`.

Each subdirectory should contain, at-minimum an executable `generate.sh`
script which will be called by `tox` to create the codeplug.

The output top-level dir may be specified by the `OUTPUT` environment
variable.

`kf7hvm/k7abd/Digital-Repeaters__PNWDigital.csv.csv` adds repeaters that are
missing from PNWDigital's own file to the PNWDigital zone. It needs the doubled
extension: named `Digital-Repeaters__PNWDigital.csv`, it would replace their file.
