pkgname = "peg"
pkgver = "0.1.18"
pkgrel = 0
build_style = "makefile"
pkgdesc = "Wayland output power management"
license = "MIT"
url = "https://www.piumarta.com/software/peg"
source = f"https://www.piumarta.com/software/peg/peg-{pkgver}.tar.gz"
sha256 = "20193bdd673fc7487a38937e297fff08aa73751b633a086ac28c3b34890f9084"
hardening = ["vis", "cfi"]

def init_install(self):
    self.make_install_args += [f"ROOT={self.chroot_destdir}"]
    self.make_install_args += [f"MANDIR={self.chroot_destdir}/usr/share/man/man1"]

def post_install(self):
    self.install_license("LICENSE.txt")
