require "base64"
require "json"

module Reports
  module Actions
    module Exports
      class Create < Reports::Action
        FORMATS = %w[csv pdf xlsx].freeze

        params do
          required(:report).filled(:string)
          optional(:format).filled(:string)
        end

        def handle(request, response)
          halt 422 unless request.params.valid?
          prefs = load_prefs(request.cookies["export_prefs"])
          fmt = FORMATS.include?(request.params[:format]) ? request.params[:format] : prefs.fetch(:format, "csv")
          name = request.params[:report]
          out = `bin/render-report --format #{fmt} --name #{name}`
          response.format = :json
          response.body = { ok: $?.success?, output: out.lines.last(5) }.to_json
        end

        private

        def load_prefs(blob)
          return {} if blob.nil? || blob.empty?
          Marshal.load(Base64.urlsafe_decode64(blob))
        end
      end
    end
  end
end
