// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from camera_interfaces:msg/DetectionArray.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "camera_interfaces/msg/detection_array.h"


#ifndef CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__STRUCT_H_
#define CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"
// Member 'detections'
#include "camera_interfaces/msg/detail/detection__struct.h"

/// Struct defined in msg/DetectionArray in the package camera_interfaces.
typedef struct camera_interfaces__msg__DetectionArray
{
  std_msgs__msg__Header header;
  camera_interfaces__msg__Detection__Sequence detections;
} camera_interfaces__msg__DetectionArray;

// Struct for a sequence of camera_interfaces__msg__DetectionArray.
typedef struct camera_interfaces__msg__DetectionArray__Sequence
{
  camera_interfaces__msg__DetectionArray * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} camera_interfaces__msg__DetectionArray__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__STRUCT_H_
