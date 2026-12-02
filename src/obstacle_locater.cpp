#include <chrono>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "tf2_geometry_msgs/tf2_geometry_msgs.h"
#include "geometry_msgs/msg/point_stamped.hpp"
#include "tf2_ros/transform_listener.h"
#include "tf2_ros/buffer.h"

using namespace std::chrono_literals;

class ObstacleLocater : public rclcpp::Node
{
public:
  ObstacleLocater() : Node("obstacle_locater")
  {
    tf_buffer_ = std::make_shared<tf2_ros::Buffer>(this->get_clock());
    tf_listener_ = std::make_shared<tf2_ros::TransformListener>(*tf_buffer_);
    target_ = declare_parameter<std::string>("target", "odom");
    timer_ = create_wall_timer(1s, [this]() { locate(); });
    }
private:
    std::shared_ptr<tf2_ros::Buffer> tf_buffer_;
    std::shared_ptr<tf2_ros::TransformListener> tf_listener_;
    rclcpp::TimerBase::SharedPtr timer_;
    std::string target_;
    
    void locate()
    {
        geometry_msgs::msg::PointStamped point_in, point_out;
        point_in.header.frame_id = "base_link";
        point_in.header.stamp = this->now();
        point_in.point.x = 1;
        point_in.point.y = 0.0;
        point_in.point.z = 0.0;
    
        try
        {
        point_out = tf_buffer_->transform(point_in, target_, tf2::durationFromSec(0.1));
        RCLCPP_INFO(this->get_logger(), "Obstacle location in %s: (%.2f, %.2f, %.2f)",
                    target_.c_str(),
                    point_out.point.x,
                    point_out.point.y,
                    point_out.point.z);
        }
        catch (const tf2::TransformException &ex)
        {
        RCLCPP_WARN(this->get_logger(), "Could not transform: %s", ex.what());
        }
    }
    };

    int main(int argc, char **argv)
    {
        rclcpp::init(argc, argv);
        rclcpp::spin(std::make_shared<ObstacleLocater>());
        rclcpp::shutdown();
        return 0;
    }