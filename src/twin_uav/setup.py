from setuptools import find_packages, setup

package_name = 'twin_uav'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Dhruv',
    maintainer_email='kaushik.dhruv12@proton.me',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
	'state_publisher = twin_uav.state_publisher:main',
        'kinematic_controller = twin_uav.kinematic_controller:main',
        'teleop = twin_uav.teleop:main',
        'synthetic_imu = twin_uav.synthetic_imu:main',
        'test_imu_static = twin_uav.test_imu_static:main',
	'waypoint_runner = twin_uav.waypoint_runner:main',
	'cloud_time_adapter = twin_uav.cloud_time_adapter:main',
	'ground_tf = twin_uav.ground_tf:main',
	'cloud_mux = twin_uav.cloud_mux:main', 
        ],
    },
)
