// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from camera_interfaces:msg/Detection.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "camera_interfaces/msg/detection.h"


#ifndef CAMERA_INTERFACES__MSG__DETAIL__DETECTION__STRUCT_H_
#define CAMERA_INTERFACES__MSG__DETAIL__DETECTION__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'class_name'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/Detection in the package camera_interfaces.
typedef struct camera_interfaces__msg__Detection
{
  rosidl_runtime_c__String class_name;
  float confidence;
  int32_t x_min;
  int32_t y_min;
  int32_t x_max;
  int32_t y_max;
} camera_interfaces__msg__Detection;

// Struct for a sequence of camera_interfaces__msg__Detection.
typedef struct camera_interfaces__msg__Detection__Sequence
{
  camera_interfaces__msg__Detection * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} camera_interfaces__msg__Detection__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CAMERA_INTERFACES__MSG__DETAIL__DETECTION__STRUCT_H_
