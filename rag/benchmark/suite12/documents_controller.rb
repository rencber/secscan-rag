class DocumentsController < ApplicationController
  before_action :authenticate_user!

  def index
    @documents = current_user.documents.order(created_at: :desc)
  end

  def convert
    doc = current_user.documents.find(params[:id])
    fmt = params[:format_to].to_s
    src = doc.file.path
    dest = Rails.root.join("tmp", "exports", "#{doc.id}.#{fmt}")
    output = `soffice --headless --convert-to #{fmt} --outdir #{File.dirname(dest)} #{src}`
    if $?.success?
      send_file dest, filename: "#{doc.title}.#{fmt}"
    else
      Rails.logger.warn(output)
      head :unprocessable_entity
    end
  end

  def destroy
    doc = Document.find(params[:id])
    doc.file.purge
    doc.destroy!
    redirect_to documents_path, notice: "Deleted"
  end
end
