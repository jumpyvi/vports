pkgname = "rauc"
pkgver = "1.15.1_git20261218"
pkgrel = 0
_commit = "008b85f6"
build_style = "meson"
configure_args = ["-Dtests=false", "-Dpkcs11_engine=false"]
hostmakedepends = [
    "meson",
    "pkgconf",
]
makedepends = [
    "curl-devel",
    "dbus-devel",
    "glib-devel",
    "json-glib-devel",
    "libnl-devel",
    "linux-headers",
    "openssl4-devel",
]
pkgdesc = "Safe and Secure OTA Updates for Embedded Linux!"
license = "LGPL-2.1-or-later"
url = "https://rauc.io"
source = f"https://github.com/rauc/rauc/archive/{_commit}.tar.gz"
sha256 = "edb18d0ccefb2c035eeab8ae3973e5e02c07b66b65d1987fb44f92c64ca0fbe8"
