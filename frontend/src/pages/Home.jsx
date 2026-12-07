import {
  useEffect,
  useState,
} from "react";

import {
  getResources,
  createResource,
  deleteResource,
} from "../api/resourceApi";

import ResourceForm from "../components/ResourceForm";
import ResourceList from "../components/ResourceList";

function Home() {
  const [resources, setResources] =
    useState([]);

  async function loadResources() {
    try {
      const data =
        await getResources();
      console.log(data);
      setResources(data);
    } catch (error) {
      console.error(error);
    }
  }

  useEffect(() => {
    loadResources();
  }, []);

  async function handleCreate(
    resource
  ) {
    try {
      await createResource(resource);

      await loadResources();
    } catch (error) {
      console.error(error);
    }
  }

  async function handleDelete(id) {
    try {
      await deleteResource(id);

      await loadResources();
    } catch (error) {
      console.error(error);
    }
  }

  return (
    <div
      style={{
        maxWidth: "900px",
        margin: "0 auto",
        padding: "2rem",
      }}
    >
      <h1>
        DevOps Learning Hub
      </h1>

      <ResourceForm
        onSubmit={
          handleCreate
        }
      />

      <hr />

      <ResourceList
        resources={resources}
        onDelete={
          handleDelete
        }
      />
    </div>
  );
}

export default Home;
