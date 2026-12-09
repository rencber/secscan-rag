class ReportsController < ApplicationController
  before_action :authenticate_user!

  def show
    @report = current_user.reports.find(params[:id])
  end

  def export
    report = current_user.reports.find(params[:id])
    fmt = %w[pdf png].include?(params[:fmt]) ? params[:fmt] : "pdf"
    out = Rails.root.join("tmp", "exports", "#{report.id}-#{Time.now.to_i}.#{fmt}")
    ok = system("wkhtmltopdf --quiet --title '#{params[:title]}' #{report_url(report)} #{out}")
    if ok
      send_file out, disposition: "attachment"
    else
      head :unprocessable_entity
    end
  end

  def finish
    flash[:notice] = "Export queued"
    redirect_to params[:return_to].presence || reports_path, allow_other_host: true
  end
end
