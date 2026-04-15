// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from camera_interfaces:msg/DetectionArray.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "camera_interfaces/msg/detail/detection_array__rosidl_typesupport_introspection_c.h"
#include "camera_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "camera_interfaces/msg/detail/detection_array__functions.h"
#include "camera_interfaces/msg/detail/detection_array__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `detections`
#include "camera_interfaces/msg/detection.h"
// Member `detections`
#include "camera_interfaces/msg/detail/detection__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  camera_interfaces__msg__DetectionArray__init(message_memory);
}

void camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_fini_function(void * message_memory)
{
  camera_interfaces__msg__DetectionArray__fini(message_memory);
}

size_t camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__size_function__DetectionArray__detections(
  const void * untyped_member)
{
  const camera_interfaces__msg__Detection__Sequence * member =
    (const camera_interfaces__msg__Detection__Sequence *)(untyped_member);
  return member->size;
}

const void * camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__get_const_function__DetectionArray__detections(
  const void * untyped_member, size_t index)
{
  const camera_interfaces__msg__Detection__Sequence * member =
    (const camera_interfaces__msg__Detection__Sequence *)(untyped_member);
  return &member->data[index];
}

void * camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__get_function__DetectionArray__detections(
  void * untyped_member, size_t index)
{
  camera_interfaces__msg__Detection__Sequence * member =
    (camera_interfaces__msg__Detection__Sequence *)(untyped_member);
  return &member->data[index];
}

void camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__fetch_function__DetectionArray__detections(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const camera_interfaces__msg__Detection * item =
    ((const camera_interfaces__msg__Detection *)
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__get_const_function__DetectionArray__detections(untyped_member, index));
  camera_interfaces__msg__Detection * value =
    (camera_interfaces__msg__Detection *)(untyped_value);
  *value = *item;
}

void camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__assign_function__DetectionArray__detections(
  void * untyped_member, size_t index, const void * untyped_value)
{
  camera_interfaces__msg__Detection * item =
    ((camera_interfaces__msg__Detection *)
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__get_function__DetectionArray__detections(untyped_member, index));
  const camera_interfaces__msg__Detection * value =
    (const camera_interfaces__msg__Detection *)(untyped_value);
  *item = *value;
}

bool camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__resize_function__DetectionArray__detections(
  void * untyped_member, size_t size)
{
  camera_interfaces__msg__Detection__Sequence * member =
    (camera_interfaces__msg__Detection__Sequence *)(untyped_member);
  camera_interfaces__msg__Detection__Sequence__fini(member);
  return camera_interfaces__msg__Detection__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_member_array[2] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(camera_interfaces__msg__DetectionArray, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "detections",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(camera_interfaces__msg__DetectionArray, detections),  // bytes offset in struct
    NULL,  // default value
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__size_function__DetectionArray__detections,  // size() function pointer
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__get_const_function__DetectionArray__detections,  // get_const(index) function pointer
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__get_function__DetectionArray__detections,  // get(index) function pointer
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__fetch_function__DetectionArray__detections,  // fetch(index, &value) function pointer
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__assign_function__DetectionArray__detections,  // assign(index, value) function pointer
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__resize_function__DetectionArray__detections  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_members = {
  "camera_interfaces__msg",  // message namespace
  "DetectionArray",  // message name
  2,  // number of fields
  sizeof(camera_interfaces__msg__DetectionArray),
  false,  // has_any_key_member_
  camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_member_array,  // message members
  camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_init_function,  // function to initialize message memory (memory has to be allocated)
  camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_type_support_handle = {
  0,
  &camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_members,
  get_message_typesupport_handle_function,
  &camera_interfaces__msg__DetectionArray__get_type_hash,
  &camera_interfaces__msg__DetectionArray__get_type_description,
  &camera_interfaces__msg__DetectionArray__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_camera_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, camera_interfaces, msg, DetectionArray)() {
  camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, camera_interfaces, msg, Detection)();
  if (!camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_type_support_handle.typesupport_identifier) {
    camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &camera_interfaces__msg__DetectionArray__rosidl_typesupport_introspection_c__DetectionArray_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
