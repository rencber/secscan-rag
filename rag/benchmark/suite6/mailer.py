"""HTML e-mail rendering."""
from jinja2 import Environment, FileSystemLoader

env = Environment(loader=FileSystemLoader("/srv/mail"), autoescape=False)


def render_invite(inviter_name, team_name):
    tpl = env.get_template("invite.html")
    return tpl.render(inviter=inviter_name, team=team_name)
