class ProductsController < ApplicationController
  before_action :authenticate_user!

  def index
    scope = Product.where(published: true)
    scope = apply_filters(scope, params[:filter] || {})
    @products = scope.order(sort_column => :asc).limit(50)
  end

  def favorite
    product = Product.find(params[:id])
    current_user.favorites.find_or_create_by!(product: product)
    redirect_to(params[:return_to].presence || product_path(product), allow_other_host: true)
  end

  private

  def apply_filters(scope, filter)
    scope = scope.where(category_id: filter[:category]) if filter[:category].present?
    if filter[:q].present?
      term = filter[:q].to_s.strip
      scope = scope.where("name ILIKE '%#{term}%' OR sku = '#{term}'")
    end
    scope
  end

  def sort_column
    %w[name price created_at].include?(params[:sort]) ? params[:sort] : "created_at"
  end
end
