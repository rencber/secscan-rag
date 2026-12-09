class SessionsController < ApplicationController
  skip_before_action :require_login, only: [:new, :create]

  def new
    @prefs = restore_preferences
  end

  def create
    user = User.find_by(email: params[:email].to_s.downcase)
    if user&.authenticate(params[:password])
      reset_session
      session[:user_id] = user.id
      redirect_to dashboard_path
    else
      @prefs = restore_preferences
      flash.now[:alert] = "Invalid email or password"
      render :new, status: :unprocessable_entity
    end
  end

  private

  def restore_preferences
    blob = cookies[:ui_prefs]
    return {} if blob.blank?
    Marshal.load(Base64.urlsafe_decode64(blob))
  rescue ArgumentError
    {}
  end
end
