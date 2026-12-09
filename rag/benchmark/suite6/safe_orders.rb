# Reviewed: no known vulnerabilities (false-positive control).
class SafeOrdersController < ApplicationController
  ALLOWED_OPS = %w[archive restore].freeze

  def index
    render json: Order.where(status: params[:status]).limit(50)
  end

  def bulk
    op = params[:op]
    return head(:bad_request) unless ALLOWED_OPS.include?(op)
    Order.where(id: params[:ids]).each { |o| o.public_send(op) }
    head :ok
  end
end
