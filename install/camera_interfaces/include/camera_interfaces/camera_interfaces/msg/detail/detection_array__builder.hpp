// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from camera_interfaces:msg/DetectionArray.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "camera_interfaces/msg/detection_array.hpp"


#ifndef CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__BUILDER_HPP_
#define CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "camera_interfaces/msg/detail/detection_array__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace camera_interfaces
{

namespace msg
{

namespace builder
{

class Init_DetectionArray_detections
{
public:
  explicit Init_DetectionArray_detections(::camera_interfaces::msg::DetectionArray & msg)
  : msg_(msg)
  {}
  ::camera_interfaces::msg::DetectionArray detections(::camera_interfaces::msg::DetectionArray::_detections_type arg)
  {
    msg_.detections = std::move(arg);
    return std::move(msg_);
  }

private:
  ::camera_interfaces::msg::DetectionArray msg_;
};

class Init_DetectionArray_header
{
public:
  Init_DetectionArray_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_DetectionArray_detections header(::camera_interfaces::msg::DetectionArray::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_DetectionArray_detections(msg_);
  }

private:
  ::camera_interfaces::msg::DetectionArray msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::camera_interfaces::msg::DetectionArray>()
{
  return camera_interfaces::msg::builder::Init_DetectionArray_header();
}

}  // namespace camera_interfaces

#endif  // CAMERA_INTERFACES__MSG__DETAIL__DETECTION_ARRAY__BUILDER_HPP_
