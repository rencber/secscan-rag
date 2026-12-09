require "sinatra"
require "json"

set :bind, "127.0.0.1"

helpers do
  def manifest_from(body)
    JSON.parse(body)
  rescue JSON::ParserError
    halt 400, "invalid manifest"
  end

  def source_of(manifest)
    manifest.fetch("source", "feeds/default.csv").to_s
  end

  def load_rows(location)
    rows = []
    open(location) do |io|
      io.each_line { |line| rows << line.chomp.split(",") }
    end
    rows
  end
end

post "/import" do
  manifest = manifest_from(request.body.read)
  rows = load_rows(source_of(manifest))
  content_type :json
  { imported: rows.length, columns: rows.first&.length.to_i }.to_json
end
