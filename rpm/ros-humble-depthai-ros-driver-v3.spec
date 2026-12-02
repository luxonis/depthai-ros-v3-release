%bcond_without tests
%bcond_without weak_deps

%global __os_install_post %(echo '%{__os_install_post}' | sed -e 's!/usr/lib[^[:space:]]*/brp-python-bytecompile[[:space:]].*$!!g')
%global __provides_exclude_from ^/opt/ros/humble/.*$
%global __requires_exclude_from ^/opt/ros/humble/.*$

%global __cmake_in_source_build 1

Name:           ros-humble-depthai-ros-driver-v3
Version:        3.5.0
Release:        1%{?dist}%{?release_suffix}
Summary:        ROS depthai_ros_driver_v3 package

License:        MIT
URL:            https://index.ros.org/p/depthai_ros_driver_v3/#humble
Source0:        %{name}-%{version}.tar.gz

Requires:       ros-humble-ament-cmake-auto
Requires:       ros-humble-backward-ros
Requires:       ros-humble-camera-calibration
Requires:       ros-humble-camera-info-manager
Requires:       ros-humble-cv-bridge
Requires:       ros-humble-depthai-bridge-v3
Requires:       ros-humble-depthai-descriptions-v3
Requires:       ros-humble-depthai-ros-msgs-v3
Requires:       ros-humble-depthai-v3 >= 3.12.0
Requires:       ros-humble-diagnostic-msgs
Requires:       ros-humble-diagnostic-updater
Requires:       ros-humble-ffmpeg-image-transport-msgs
Requires:       ros-humble-geometry-msgs
Requires:       ros-humble-image-pipeline
Requires:       ros-humble-image-transport
Requires:       ros-humble-image-transport-plugins
Requires:       ros-humble-nav-msgs
Requires:       ros-humble-pluginlib
Requires:       ros-humble-rclcpp
Requires:       ros-humble-rclcpp-components
Requires:       ros-humble-sensor-msgs
Requires:       ros-humble-std-msgs
Requires:       ros-humble-std-srvs
Requires:       ros-humble-tf2-ros
Requires:       ros-humble-vision-msgs
Requires:       ros-humble-ros-workspace
BuildRequires:  ros-humble-ament-cmake
BuildRequires:  ros-humble-ament-cmake-auto
BuildRequires:  ros-humble-ament-cmake-python
BuildRequires:  ros-humble-backward-ros
BuildRequires:  ros-humble-camera-calibration
BuildRequires:  ros-humble-camera-info-manager
BuildRequires:  ros-humble-cv-bridge
BuildRequires:  ros-humble-depthai-bridge-v3
BuildRequires:  ros-humble-depthai-descriptions-v3
BuildRequires:  ros-humble-depthai-ros-msgs-v3
BuildRequires:  ros-humble-depthai-v3 >= 3.12.0
BuildRequires:  ros-humble-diagnostic-msgs
BuildRequires:  ros-humble-diagnostic-updater
BuildRequires:  ros-humble-ffmpeg-image-transport-msgs
BuildRequires:  ros-humble-geometry-msgs
BuildRequires:  ros-humble-image-pipeline
BuildRequires:  ros-humble-image-transport
BuildRequires:  ros-humble-image-transport-plugins
BuildRequires:  ros-humble-nav-msgs
BuildRequires:  ros-humble-pluginlib
BuildRequires:  ros-humble-rclcpp
BuildRequires:  ros-humble-rclcpp-components
BuildRequires:  ros-humble-sensor-msgs
BuildRequires:  ros-humble-std-msgs
BuildRequires:  ros-humble-std-srvs
BuildRequires:  ros-humble-tf2-ros
BuildRequires:  ros-humble-vision-msgs
BuildRequires:  ros-humble-ros-workspace
Provides:       %{name}-devel = %{version}-%{release}
Provides:       %{name}-doc = %{version}-%{release}
Provides:       %{name}-runtime = %{version}-%{release}

%if 0%{?with_tests}
BuildRequires:  python%{python3_pkgversion}-numpy
BuildRequires:  ros-humble-ament-cmake-gtest
BuildRequires:  ros-humble-ament-cmake-ros
BuildRequires:  ros-humble-composition-interfaces
BuildRequires:  ros-humble-launch-testing-ament-cmake
BuildRequires:  ros-humble-rcl-interfaces
BuildRequires:  ros-humble-rclpy
BuildRequires:  ros-humble-tf2-msgs
%endif

%description
Depthai ROS Monolithic node.

%prep
%autosetup -p1

%build
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
mkdir -p .obj-%{_target_platform} && cd .obj-%{_target_platform}
%cmake3 \
    -UINCLUDE_INSTALL_DIR \
    -ULIB_INSTALL_DIR \
    -USYSCONF_INSTALL_DIR \
    -USHARE_INSTALL_PREFIX \
    -ULIB_SUFFIX \
    -DCMAKE_INSTALL_PREFIX="/opt/ros/humble" \
    -DAMENT_PREFIX_PATH="/opt/ros/humble" \
    -DCMAKE_PREFIX_PATH="/opt/ros/humble" \
    -DSETUPTOOLS_DEB_LAYOUT=OFF \
%if !0%{?with_tests}
    -DBUILD_TESTING=OFF \
%endif
    ..

%make_build

%install
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
%make_install -C .obj-%{_target_platform}

%if 0%{?with_tests}
%check
# Look for a Makefile target with a name indicating that it runs tests
TEST_TARGET=$(%__make -qp -C .obj-%{_target_platform} | sed "s/^\(test\|check\):.*/\\1/;t f;d;:f;q0")
if [ -n "$TEST_TARGET" ]; then
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
CTEST_OUTPUT_ON_FAILURE=1 \
    %make_build -C .obj-%{_target_platform} $TEST_TARGET || echo "RPM TESTS FAILED"
else echo "RPM TESTS SKIPPED"; fi
%endif

%files
/opt/ros/humble

%changelog
* Wed Dec 02 2026 Aljaž Sebastjan Ahtik <sebastjan.ahtik@luxonis.com> - 3.5.0-1
- Autogenerated by Bloom

* Thu Jun 11 2026 Aljaž Sebastjan Ahtik <sebastjan.ahtik@luxonis.com> - 3.3.0-1
- Autogenerated by Bloom

* Fri May 15 2026 Matevz Morato <matevz.morato@luxonis.com> - 3.2.1-1
- Autogenerated by Bloom

* Thu Mar 12 2026 Matevz Morato <matevz.morato@luxonis.com> - 3.1.1-1
- Autogenerated by Bloom

