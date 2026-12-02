#include <algorithm>
#include <memory>
#include <string>
#include <cmath>
#include <chrono>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/transform_stamped.hpp"
#include "tf2_ros/transform_broadcaster.h"
#include "tf2/LinearMath/Quaternion.h"

using namespace std::chrono_literals;

class DiffbotOdom : public rclcpp::Node
{
public:
  DiffbotOdom() : Node("diffbot_odom")
  {
    // Create a TransformBroadcaster
    v_ =declare_parameter<double>("v", 0.5);
    w_ =declare_parameter<double>("w", 1.0);
    stop_after_ =declare_parameter<double>("stop_after", 0.0);
    broadcaster_ = std::make_shared<tf2_ros::TransformBroadcaster>(this);
    timer_ = create_wall_timer(20ms, [this]() { step(0.02); });
  }
private:
  std::shared_ptr<tf2_ros::TransformBroadcaster> broadcaster_;
  rclcpp::TimerBase::SharedPtr timer_;
  double v_ = 0.5;
  double w_ = 1.0;
  double stop_after_ = 0.0;
  double x_ = 0.0;
  double y_ = 0.0;
  double theta_ = 0.0;
  double time_elapsed_ = 0.0;

  void step(double dt)
  {
    if (stop_after_ > 0.0 )
    {
      dt = std::clamp(stop_after_ - time_elapsed_, 0.0, dt);
    }

    // Update the robot's pose based on the velocity and angular velocity
    const double th0 = theta_;
    theta_ += w_ * dt;

    if (std::fabs(w_ * dt) < 1e-6) {
      x_ += v_ * std::cos(th0) * dt;
      y_ += v_ * std::sin(th0) * dt;
    } else {
      const double r = v_ / w_;
      x_ += r * (std::sin(theta_) - std::sin(th0));
      y_ -= r * (std::cos(theta_) - std::cos(th0));
    }
    theta_ += w_ * dt;

    // Create a TransformStamped message
    geometry_msgs::msg::TransformStamped transformStamped;
    transformStamped.header.stamp = this->now();
    transformStamped.header.frame_id = "odom";
    transformStamped.child_frame_id = "base_link";
    transformStamped.transform.translation.x = x_;
    transformStamped.transform.translation.y = y_;
    transformStamped.transform.translation.z = 0.0;

    tf2::Quaternion q;
    q.setRPY(0, 0, theta_);
    transformStamped.transform.rotation.x = q.x();
    transformStamped.transform.rotation.y = q.y();
    transformStamped.transform.rotation.z = q.z();
    transformStamped.transform.rotation.w = q.w();

    // Broadcast the transform
    broadcaster_->sendTransform(transformStamped);

    time_elapsed_ += dt;
  }
};

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<DiffbotOdom>());
  rclcpp::shutdown();
  return 0;
}   