import shortuuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from sqlalchemy import String, ForeignKey, Integer
from settings.database import Base


class V2rayPlansModel(Base):
    __tablename__ = "v2ray-plans"
    plan_id: Mapped[str] = mapped_column(String(40), default=shortuuid.uuid())
    plan_volume: Mapped[int]
    plan_deadline: Mapped[int]
    plan_price: Mapped[float]
