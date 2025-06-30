import shortuuid
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from settings.database import Base


class V2rayPlansModel(Base):
    __tablename__ = "v2ray-plans"
    plan_id: Mapped[str] = mapped_column(String(40), default=shortuuid.uuid, unique=True)
    plan_volume: Mapped[int] = mapped_column(nullable=True)  # if plan_volume is None -> unlimited volume
    plan_deadline: Mapped[int]
    plan_price: Mapped[float]
    plan_user_limit: Mapped[int] = mapped_column(nullable=True)  # if plan_user_limit is None -> unlimited user


class V2rayServiceModel(Base):
    __tablename__ = "v2ray-services"
    service_id: Mapped[str] = mapped_column(String(40), default=shortuuid.uuid, unique=True)
    service_name: Mapped[str]
    service_volume: Mapped[int] = mapped_column(nullable=True)  # if service_volume is None -> unlimited volume
    service_user_limit: Mapped[int] = mapped_column(nullable=True)  # if service_user_limit is None -> unlimited user
    service_created_time: Mapped[datetime] = mapped_column(default=datetime.now)
    service_expire_time: Mapped[datetime]
    service_is_deleted: Mapped[bool] = mapped_column(default=True)
    service_price: Mapped[float]
    service_sub_url: Mapped[str]
    is_test_service: Mapped[bool]
    expired_notification_number: Mapped[int] = mapped_column(default=0)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.user_id'))
    user: Mapped["UserModel"] = relationship("UserModel", back_populates="v2ray_services")
    
from models.user_model import UserModel
