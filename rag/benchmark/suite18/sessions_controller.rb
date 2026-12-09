class SessionsController < ApplicationController
  skip_before_action :require_login, only: [:new, :create]

  def new
    @return_to = params[:return_to]
  end

  def create
    user = User.find_by(email: params[:email].to_s.downcase)
    if user&.authenticate(params[:password])
      reset_session
      session[:user_id] = user.id
      cookies[:remember] = { value: user.remember_token, expires: 30.days.from_now }
      redirect_to after_login_path, allow_other_host: true
    else
      flash.now[:alert] = "Invalid email or password"
      render :new, status: :unprocessable_entity
    end
  end

  def destroy
    reset_session
    cookies.delete(:remember)
    redirect_to root_path
  end

  private

  def after_login_path
    target = params[:return_to].presence || session.delete(:return_to)
    target.presence || dashboard_path
  end
end
