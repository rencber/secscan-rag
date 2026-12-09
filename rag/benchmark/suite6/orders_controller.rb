# Orders admin
class OrdersController < ApplicationController
  def index
    @orders = Order.where("status = '#{params[:status]}'").limit(50)
    render json: @orders
  end

  def bulk
    Order.public_send(params[:op], params[:ids])
    head :ok
  end

  def done
    redirect_to params[:back]
  end
end
