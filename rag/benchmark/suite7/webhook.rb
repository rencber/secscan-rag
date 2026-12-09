require 'sinatra'
require 'open-uri'
require 'base64'
require 'json'

class JobState
  attr_accessor :step, :payload
end

helpers do
  def restore_state(blob)
    Marshal.load(Base64.urlsafe_decode64(blob))
  end

  def notify(callback, body)
    URI.open(callback, 'X-Event' => 'job.finished', read_timeout: 5) do |io|
      io.read
    end
  rescue StandardError => e
    logger.warn("callback failed: #{e.message}")
  end
end

post '/jobs/resume' do
  state = restore_state(request.cookies['job_state'].to_s)
  state.step += 1
  { step: state.step }.to_json
end

post '/jobs/:id/complete' do
  data = JSON.parse(request.body.read)
  notify(data['callback_url'], { id: params[:id] })
  status 202
end
