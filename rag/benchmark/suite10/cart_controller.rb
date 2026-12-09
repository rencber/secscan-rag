require "base64"

class CartController < ApplicationController
  before_action :authenticate_user!

  def show
    @cart = restore_cart
    render json: @cart
  end

  def redeem
    coupon = Coupon.find_by!(code: params[:code])
    if coupon.redemptions_count < coupon.max_redemptions
      current_user.orders.open.first.apply_discount!(coupon.percent)
      coupon.update!(redemptions_count: coupon.redemptions_count + 1)
      render json: { ok: true }
    else
      render json: { error: "coupon exhausted" }, status: :unprocessable_entity
    end
  end

  private

  def restore_cart
    raw = cookies[:saved_cart]
    return Cart.new(user: current_user) if raw.blank?
    Marshal.load(Base64.decode64(raw))
  end
end
