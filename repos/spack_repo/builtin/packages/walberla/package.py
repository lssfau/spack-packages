# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Walberla(CMakePackage):
    """waLBerla (widely applicable Lattice Boltzmann from Erlangen) is a massively parallel
    framework for multiphysics simulation applications. Beyond computational fluid dynamics
    with the lattice Boltzmann method, the framework features multiphase and free-surface
    flows, rigid body and particle dynamics, and fluid-structure coupling with moving
    geometries."""

    homepage = "https://www.walberla.net/"
    url = "https://gitos.rrze.fau.de/cs10/walberla/walberla/-/archive/v7.5/walberla-v7.5.tar.gz"
    git = "https://gitos.rrze.fau.de/cs10/walberla/walberla.git"

    maintainers("Pitt0s")

    license("GPL-3.0-or-later")

    # TODO: replace the pinned commit with version("7.5", sha256="...") when the v7.5 tag exists.
    version("master", branch="master")
    version("master-d2cdf39", commit="d2cdf39df3890231a6ea0a63bc44af0bb7253d7e")

    variant("mpi", default=True, description="Build with MPI")
    variant("openmp", default=False, description="Build with OpenMP")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@4.2:", type="build")

    # Projects that use the installed waLBerla call find_package(MPI) again,
    # so MPI is a link dependency.
    depends_on("mpi@3.1:", when="+mpi")

    # Minimum compiler versions, from cmake/CompilerOptions.cmake in waLBerla
    conflicts("%cxx=gcc@:12", msg="waLBerla needs GCC 13 or newer")
    conflicts("%cxx=llvm@:18", msg="waLBerla needs Clang 19 or newer")
    conflicts("%cxx=intel-oneapi-compilers@:2023", msg="waLBerla needs oneAPI 2024 or newer")

    def cmake_args(self):
        args = [
            # Spack supplies all dependencies. FetchContent must not download them.
            self.define("WALBERLA_USE_FETCHCONTENT", False),
            self.define_from_variant("WALBERLA_BUILD_WITH_MPI", "mpi"),
            self.define_from_variant("WALBERLA_BUILD_WITH_OPENMP", "openmp"),
            self.define("WALBERLA_BUILD_TESTS", self.run_tests),
            self.define("WALBERLA_BUILD_TOOLS", False),
            self.define("WALBERLA_BUILD_TUTORIALS", False),
            self.define("WALBERLA_BUILD_EXAMPLES", False),
            # The documentation build downloads files.
            self.define("WALBERLA_BUILD_DOC", False),
            # Spack sets the flags for the target CPU.
            self.define("WALBERLA_OPTIMIZE_FOR_LOCALHOST", False),
        ]
        # This package does not support these features yet.
        # Turn them off, so that the build does not depend on the defaults.
        for option in [
            "WALBERLA_BUILD_WITH_CUDA",
            "WALBERLA_BUILD_WITH_HIP",
            "WALBERLA_BUILD_WITH_CODEGEN",
            "WALBERLA_BUILD_WITH_PYTHON",
            "WALBERLA_BUILD_WITH_OPENMESH",
            "WALBERLA_BUILD_WITH_METIS",
            "WALBERLA_BUILD_WITH_PARMETIS",
            "WALBERLA_ENABLE_V8CORE",
            "WALBERLA_ENABLE_SWEEPGEN",
        ]:
            args.append(self.define(option, False))
        return args
