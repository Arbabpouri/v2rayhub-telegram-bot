from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column, backref
from sqlalchemy import ForeignKey, Integer, DateTime
from typing import List
from settings.database import Base
from settings.config import ConfigVariableChangable


class UserModel(Base):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(unique=True)
    balance: Mapped[float] = mapped_column(default=ConfigVariableChangable.ENTRY_PRIZE)
    is_admin: Mapped[bool] = mapped_column(default=False)
    is_ban: Mapped[bool] = mapped_column(default=False)
    referral_active: Mapped[bool] = mapped_column(nullable=True, default=None)
    referral_income: Mapped[int] = mapped_column(default=0)
    invited_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.user_id"), nullable=True, default=None)
    referrals: Mapped[List["UserModel"]] = relationship('UserModel', remote_side=[user_id], backref=backref('user_referrals'))
    join_time: Mapped[DateTime] = mapped_column(DateTime(timezone=False), default=datetime.now)
    factors: Mapped[List["DepositModel"]] = relationship("DepositModel", back_populates='user', foreign_keys="DepositModel.user_id")
    v2ray_services: Mapped[List["V2rayServiceModel"]] = relationship("V2rayServiceModel", back_populates='user')

from models.deposit_model import DepositModel
from models.v2ray_models import V2rayServiceModel
