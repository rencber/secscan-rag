require 'sinatra'
require 'sequel'
require 'bcrypt'

DB = Sequel.connect(ENV.fetch('DATABASE_URL'))
enable :sessions

helpers do
  def issue_reset_token(user)
    token = rand(36**12).to_s(36)
    DB[:password_resets].insert(user_id: user[:id], token: token, created_at: Time.now)
    Mailer.deliver(user[:email], "Reset your password: https://app.example.com/reset?token=#{token}")
    token
  end
end

post '/forgot' do
  user = DB[:users].where(email: params[:email]).first
  issue_reset_token(user) if user
  redirect to('/login?sent=1')
end

post '/reset' do
  row = DB[:password_resets].where(token: params[:token]).first
  halt 403 unless row
  halt 403 if Time.now - row[:created_at] > 3600
  halt 422 if params[:password].to_s.length < 12
  DB[:users].where(id: row[:user_id]).update(password_digest: BCrypt::Password.create(params[:password]))
  DB[:password_resets].where(id: row[:id]).delete
  session[:user_id] = row[:user_id]
  redirect params[:next] || '/dashboard'
end
