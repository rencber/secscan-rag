require "sidekiq"
require "tmpdir"

class ThumbnailJob
  include Sidekiq::Job
  sidekiq_options queue: :media, retry: 3

  SIZES = { "small" => "160x160", "medium" => "480x480", "large" => "1024x1024" }.freeze

  def perform(upload_id, size_key, tag_filter = nil)
    upload = Upload.find(upload_id)
    dims = SIZES.fetch(size_key, SIZES["small"])
    out_path = File.join(Dir.tmpdir, "thumb-#{upload.id}.jpg")
    cmd = build_command(upload.storage_path, dims, upload.original_filename, out_path)
    raise "convert failed for #{upload.id}" unless system(cmd)

    tags = upload.tags
    tags = tags.select { |t| t =~ Regexp.new(tag_filter) } if tag_filter.present?
    upload.thumbnails.create!(size: size_key, path: out_path, tags: tags)
  end

  private

  def build_command(src, dims, label, out)
    [
      "convert",
      src.to_s,
      "-resize #{dims}",
      "-set comment '#{label}'",
      out
    ].join(" ")
  end
end
