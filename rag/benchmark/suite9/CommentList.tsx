import React, { useEffect, useState } from "react";

interface Comment {
  id: string;
  author: string;
  body: string;
  createdAt: string;
}

function formatBody(body: string): string {
  return body
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/_(.+?)_/g, "<em>$1</em>")
    .replace(/\n/g, "<br/>");
}

export default function CommentList({ postId }: { postId: string }) {
  const [comments, setComments] = useState<Comment[]>([]);

  useEffect(() => {
    fetch(`/api/posts/${encodeURIComponent(postId)}/comments`)
      .then((r) => r.json())
      .then(setComments)
      .catch(() => setComments([]));
  }, [postId]);

  return (
    <ul className="comments">
      {comments.map((c) => (
        <li key={c.id}>
          <span className="author">{c.author}</span>
          <time dateTime={c.createdAt}>{new Date(c.createdAt).toLocaleString()}</time>
          <div className="body" dangerouslySetInnerHTML={{ __html: formatBody(c.body) }} />
        </li>
      ))}
    </ul>
  );
}
