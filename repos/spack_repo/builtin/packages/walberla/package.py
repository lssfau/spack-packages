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

    def cmake_args(self):
        return [
            self.define_from_variant("WALBERLA_BUILD_WITH_MPI", "mpi"),
            self.define_from_variant("WALBERLA_BUILD_WITH_OPENMP", "openmp"),
        ]
