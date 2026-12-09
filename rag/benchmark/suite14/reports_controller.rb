require "base64"
require "shellwords"
require "yaml"

class ReportsController < ApplicationController
  before_action :authenticate_user!

  def export
    report = current_user.reports.find(params[:id])
    opts = export_options(params[:paper] || "A4")
    out_path = Rails.root.join("tmp", "exports", "report-#{report.id}.pdf")
    ok = system("wkhtmltopdf #{opts} #{Shellwords.escape(report_url(report))} #{out_path}")
    return head(:unprocessable_entity) unless ok

    send_file out_path, type: "application/pdf"
  end

  def restore_layout
    layout = YAML.unsafe_load(Base64.decode64(cookies[:dash_layout].to_s))
    current_user.update!(dashboard_columns: layout.fetch("columns", 3))
    redirect_to dashboard_path
  end

  private

  def export_options(paper)
    "--page-size #{paper} --quiet"
  end
end
