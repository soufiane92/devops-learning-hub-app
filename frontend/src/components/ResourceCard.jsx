function ResourceCard({
  resource,
  onDelete,
}) {
  return (
    <div
      style={{
        border: "1px solid #cccccc",
        borderRadius: "8px",
        padding: "16px",
        marginBottom: "16px",
      }}
    >
      <h3>{resource.title}</h3>

      <p>
        <strong>Category:</strong>{" "}
        {resource.category}
      </p>

      <p>
        <strong>Description:</strong>{" "}
        {resource.description}
      </p>

      <p>
        <a
          href={resource.url}
          target="_blank"
          rel="noopener noreferrer"
        >
          Open Resource
        </a>
      </p>

      <button
        onClick={() =>
          onDelete(resource.id)
        }
      >
        Delete
      </button>
    </div>
  );
}

export default ResourceCard;
