pkgname = "genimage"
pkgver = "20"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
]
makedepends = [
    "libconfuse-devel",
    "linux-headers",
]
pkgdesc = "Tool to generate multiple filesystem and flash images from a tree"
license = "GPL-2.0-or-later"
url = "https://github.com/pengutronix/genimage"
source = f"https://github.com/pengutronix/genimage/releases/download/v{pkgver}/genimage-{pkgver}.tar.xz"
sha256 = "397545be2fa52d482c5fba9a11897c61324bfc559ea0efb700b9edba7a807b55"
# Checks are too strict for now (todo)
options = ["!check"]
