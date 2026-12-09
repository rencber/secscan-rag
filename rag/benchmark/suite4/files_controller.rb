# Attachments controller
class FilesController < ApplicationController
  UPLOAD_DIR = Rails.root.join("storage", "uploads")

  def create
    path = File.join(UPLOAD_DIR, params[:name])
    File.open(path, "wb") { |f| f.write(request.body.read) }
    head :created
  end

  def import_settings
    settings = YAML.unsafe_load(params[:settings])
    current_user.update(settings: settings)
    head :ok
  end

  def calc
    render plain: eval(params[:expr]).to_s
  end
end
