import axios from "axios";

const API_BASE_URL = "/api/resources";

export async function getResources() {
  const response = await axios.get(
    API_BASE_URL
  );

  return response.data;
}

export async function getResource(id) {
  const response = await axios.get(
    `${API_BASE_URL}/${id}`
  );

  return response.data;
}

export async function createResource(
  resource
) {
  const response = await axios.post(
    API_BASE_URL,
    resource
  );

  return response.data;
}

export async function updateResource(
  id,
  resource
) {
  const response = await axios.put(
    `${API_BASE_URL}/${id}`,
    resource
  );

  return response.data;
}

export async function deleteResource(id) {
  await axios.delete(
    `${API_BASE_URL}/${id}`
  );
}
