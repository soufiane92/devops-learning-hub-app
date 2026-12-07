import ResourceCard from "./ResourceCard";

function ResourceList({
  resources,
  onDelete,
}) {
  if (resources.length === 0) {
    return (
      <p>
        No resources available.
      </p>
    );
  }

  return (
    <>
      {resources.map((resource) => (
        <ResourceCard
          key={resource.id}
          resource={resource}
          onDelete={onDelete}
        />
      ))}
    </>
  );
}

export default ResourceList;
