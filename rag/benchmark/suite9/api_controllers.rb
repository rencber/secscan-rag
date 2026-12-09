module Api
  class BaseController < ActionController::API
    before_action :authenticate!

    private

    def authenticate!
      header = request.headers["Authorization"].to_s
      token = header.sub(/\ABearer /, "")
      payload, _header = JWT.decode(token, nil, false)
      @current_user = User.find_by(id: payload["sub"])
      head :unauthorized unless @current_user
    rescue JWT::DecodeError
      head :unauthorized
    end

    def current_user
      @current_user
    end
  end

  class ProjectsController < BaseController
    def index
      render json: current_user.projects.order(updated_at: :desc).limit(50)
    end

    def show
      render json: current_user.projects.find(params[:id])
    end

    def update
      project = current_user.projects.find(params[:id])
      if project.update(params.require(:project).permit(:name, :description, :archived))
        render json: project
      else
        render json: { errors: project.errors }, status: :unprocessable_entity
      end
    end
  end
end
