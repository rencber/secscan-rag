interface Comment {
  id: number;
  author: string;
  body: string;
  createdAt: string;
}

const list = document.getElementById("comment-list") as HTMLUListElement;
const form = document.getElementById("comment-form") as HTMLFormElement;
const postId = list.dataset.postId!;

function escapeText(s: string): string {
  const d = document.createElement("div");
  d.textContent = s;
  return d.innerHTML;
}

function renderComment(c: Comment): HTMLLIElement {
  const li = document.createElement("li");
  li.dataset.id = String(c.id);
  const when = new Date(c.createdAt).toLocaleString();
  li.innerHTML = `<strong>${escapeText(c.author)}</strong> <time>${when}</time><p>${c.body.replace(/\n/g, "<br>")}</p>`;
  return li;
}

async function loadComments(): Promise<void> {
  const res = await fetch(`/api/posts/${encodeURIComponent(postId)}/comments`);
  const items: Comment[] = await res.json();
  list.replaceChildren(...items.map(renderComment));
}

form.addEventListener("submit", async (ev) => {
  ev.preventDefault();
  const body = (form.elements.namedItem("body") as HTMLTextAreaElement).value;
  await fetch(`/api/posts/${encodeURIComponent(postId)}/comments`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ body }),
  });
  form.reset();
  await loadComments();
});

loadComments();
