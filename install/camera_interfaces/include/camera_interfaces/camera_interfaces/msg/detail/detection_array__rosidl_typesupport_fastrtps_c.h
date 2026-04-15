// generated from rosidl_typesupport_fastrtps_c/resource/idl__rosidl_typesupport_fastrtps_c.h.em
// with input from camera_interfaces:msg/DetectionArray.idl
// generated code does not contain a copyright notice
#ifndef CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
#define CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_


#include <stddef.h>
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "camera_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "camera_interfaces/msg/detail/detection_array__struct.h"
#include "fastcdr/Cdr.h"

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
bool cdr_serialize_camera_interfaces__msg__DetectionArray(
  const camera_interfaces__msg__DetectionArray * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
bool cdr_deserialize_camera_interfaces__msg__DetectionArray(
  eprosima::fastcdr::Cdr &,
  camera_interfaces__msg__DetectionArray * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
size_t get_serialized_size_camera_interfaces__msg__DetectionArray(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
size_t max_serialized_size_camera_interfaces__msg__DetectionArray(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
bool cdr_serialize_key_camera_interfaces__msg__DetectionArray(
  const camera_interfaces__msg__DetectionArray * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
size_t get_serialized_size_key_camera_interfaces__msg__DetectionArray(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
size_t max_serialized_size_key_camera_interfaces__msg__DetectionArray(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_camera_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, camera_interfaces, msg, DetectionArray)();

#ifdef __cplusplus
}
#endif

#endif  // CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
