# SPDX-FileCopyrightText: 2026 Michael Zikeli <michael.zikeli@fau.de>
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Walberla(CMakePackage):
    """waLBerla (widely applicable Lattice Boltzmann from Erlangen) is a massively parallel
    framework for multiphysics simulation applications. Beyond computational fluid dynamics with
    the lattice Boltzmann method, the framework now features multiphase and free-surface flows,
    rigid body and particle dynamics as well as fluid-structure coupling with moving geometries."""

    homepage = "https://www.walberla.net/"
    url = "https://gitos.rrze.fau.de/cs10/walberla/walberla/-/archive/v7.5/walberla-v7.5.tar.gz"
    git = "https://gitos.rrze.fau.de/cs10/walberla/walberla.git"

    license("GPL-3.0-or-later")

    # version directives listed in order with the latest first
    version("7.5.0", sha256="") # TODO

    # variant directives expose build options
    variant("codegen", default=False, description="Build with lagacy generation tools")
    variant("v8", default=False, description="Build with experimental v8 backend")
    variant("sweepgen", default=False, description="Build with sweepgen generation tool")

    # dependency directives declare required software
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@4.2:", type="build")
    depends_on("mpi@3.1:", type="build")
    depends_on("backtrace", type="build")
    depends_on("threads", type="build")

    # optional dependencies
    depends_on("python@3.12:", when="+python")
    depends_on("pybind11@2.13", when="+python")
    depends_on("cuda@12.8:", type="build")
    depends_on("hip@6.1:", type="build")
    depends_on("omp", type="build")
    depends_on("openmesh@11.0:", type="build")

    def url_for_version(self, version):
        return (
            "https://gitos.rrze.fau.de/cs10/walberla/walberla/-/archive/"
            f"v{version.up_to(2)}/walberla-v{version.up_to(2)}.tar.gz"
        )
    
    # Build Instructions
    def cmake_args(self):
        return [
            self.define_from_variant("BUILD_CODEGEN", "codegen"),
            self.define("BUILD_APPS", False), 
            self.define("OPENMESH_DOCS", False)
            ]
