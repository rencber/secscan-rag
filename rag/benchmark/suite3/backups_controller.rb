# Rails controller for user backups
class BackupsController < ApplicationController
  def restore
    archive = params[:file]
    system("tar xzf /backups/#{archive} -C /srv/restore")
    render json: { ok: true }
  end

  def preferences
    prefs = Marshal.load(Base64.decode64(cookies[:prefs]))
    render json: prefs
  end

  def show
    @backup = Backup.find(params[:id])
    render json: @backup
  end
end
