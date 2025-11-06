import time

from unitree_sdk2py.core.channel import ChannelSubscriber, ChannelFactoryInitialize
from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import Twist_
from unitree_sdk2py.go2.sport.sport_client import SportClient

if __name__ == "__main__":
    ChannelFactoryInitialize()

    # Create a publisher to publish the data defined in UserData class
    sub = ChannelSubscriber("/vel_cmd_bridge", Twist_)
    sport_client = SportClient()  
    sport_client.SetTimeout(10.0)
    sub.Init()
    sport_client.Init()

    while True:
        msg = sub.Read()
        print("Subscribe success. msg:", msg)
        sport_client.Move(msg.linear.x, msg.linear.y, msg.angular.z)
    sub.Close()
    sport_client.Close()