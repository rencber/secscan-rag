require "sinatra/base"
require "json"

class ArchiveApp < Sinatra::Base
  ARCHIVE_DIR = "/var/lib/archive"
  enable :sessions

  helpers do
    def grep_options(params)
      { pattern: params["q"].to_s, ctx: params.fetch("context", "2").to_i }
    end

    def run_search(opts)
      cmd = "grep -rn -C #{opts[:ctx]} '#{opts[:pattern]}' #{ARCHIVE_DIR}"
      `#{cmd}`
    end
  end

  get "/search" do
    halt 401 unless session[:user_id]
    content_type :json
    hits = run_search(grep_options(params)).lines.first(200)
    { count: hits.size, hits: hits }.to_json
  end
end
