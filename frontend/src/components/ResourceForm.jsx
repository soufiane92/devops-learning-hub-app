import { useState } from "react";

function ResourceForm({ onSubmit }) {
  const [title, setTitle] =
    useState("");

  const [category, setCategory] =
    useState("");

  const [url, setUrl] =
    useState("");

  const [description, setDescription] =
    useState("");

  const handleSubmit = (e) => {
    e.preventDefault();

    onSubmit({
      title,
      category,
      url,
      description,
    });

    setTitle("");
    setCategory("");
    setUrl("");
    setDescription("");
  };

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <input
          type="text"
          placeholder="Title"
          value={title}
          onChange={(e) =>
            setTitle(e.target.value)
          }
          required
        />
      </div>

      <br />

      <div>
        <input
          type="text"
          placeholder="Category"
          value={category}
          onChange={(e) =>
            setCategory(e.target.value)
          }
          required
        />
      </div>

      <br />

      <div>
        <input
          type="url"
          placeholder="Resource URL"
          value={url}
          onChange={(e) =>
            setUrl(e.target.value)
          }
          required
        />
      </div>

      <br />

      <div>
        <textarea
          placeholder="Description"
          value={description}
          onChange={(e) =>
            setDescription(
              e.target.value
            )
          }
          rows="4"
        />
      </div>

      <br />

      <button type="submit">
        Add Resource
      </button>
    </form>
  );
}

export default ResourceForm;
