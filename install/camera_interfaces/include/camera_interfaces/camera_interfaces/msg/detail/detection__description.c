// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from camera_interfaces:msg/Detection.idl
// generated code does not contain a copyright notice

#include "camera_interfaces/msg/detail/detection__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_camera_interfaces
const rosidl_type_hash_t *
camera_interfaces__msg__Detection__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0xdc, 0xe7, 0xe0, 0xa1, 0x96, 0xab, 0x65, 0xcd,
      0x70, 0x21, 0x8d, 0x4e, 0x0d, 0xcd, 0xa5, 0xff,
      0x44, 0xed, 0xef, 0x41, 0x0a, 0x7d, 0x51, 0xdd,
      0xc0, 0x18, 0xf5, 0x77, 0xd9, 0x36, 0x82, 0x9e,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types

// Hashes for external referenced types
#ifndef NDEBUG
#endif

static char camera_interfaces__msg__Detection__TYPE_NAME[] = "camera_interfaces/msg/Detection";

// Define type names, field names, and default values
static char camera_interfaces__msg__Detection__FIELD_NAME__class_name[] = "class_name";
static char camera_interfaces__msg__Detection__FIELD_NAME__confidence[] = "confidence";
static char camera_interfaces__msg__Detection__FIELD_NAME__x_min[] = "x_min";
static char camera_interfaces__msg__Detection__FIELD_NAME__y_min[] = "y_min";
static char camera_interfaces__msg__Detection__FIELD_NAME__x_max[] = "x_max";
static char camera_interfaces__msg__Detection__FIELD_NAME__y_max[] = "y_max";

static rosidl_runtime_c__type_description__Field camera_interfaces__msg__Detection__FIELDS[] = {
  {
    {camera_interfaces__msg__Detection__FIELD_NAME__class_name, 10, 10},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_STRING,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {camera_interfaces__msg__Detection__FIELD_NAME__confidence, 10, 10},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {camera_interfaces__msg__Detection__FIELD_NAME__x_min, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_INT32,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {camera_interfaces__msg__Detection__FIELD_NAME__y_min, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_INT32,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {camera_interfaces__msg__Detection__FIELD_NAME__x_max, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_INT32,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {camera_interfaces__msg__Detection__FIELD_NAME__y_max, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_INT32,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
camera_interfaces__msg__Detection__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {camera_interfaces__msg__Detection__TYPE_NAME, 31, 31},
      {camera_interfaces__msg__Detection__FIELDS, 6, 6},
    },
    {NULL, 0, 0},
  };
  if (!constructed) {
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "string class_name\n"
  "float32 confidence\n"
  "int32 x_min\n"
  "int32 y_min\n"
  "int32 x_max\n"
  "int32 y_max";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
camera_interfaces__msg__Detection__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {camera_interfaces__msg__Detection__TYPE_NAME, 31, 31},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 84, 84},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
camera_interfaces__msg__Detection__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[1];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 1, 1};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *camera_interfaces__msg__Detection__get_individual_type_description_source(NULL),
    constructed = true;
  }
  return &source_sequence;
}
