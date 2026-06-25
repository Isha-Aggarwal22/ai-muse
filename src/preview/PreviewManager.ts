import { WebContainer } from "@webcontainer/api";
import { getWebContainer } from "./WebContainer";
import { buildProjectFileSystem } from "./ProjectBuilder";

export async function startPreview(project: any) {
    console.count("startPreview called");
  const webcontainer: WebContainer =
    await getWebContainer();

  console.log("Building filesystem...");

  const files = buildProjectFileSystem(project);

  console.log(files);

  await webcontainer.mount(files);

  console.log("Mounted successfully.");

  console.log("Installing dependencies...");

  const installProcess = await webcontainer.spawn(
    "npm",
    ["install"]
  );

  installProcess.output.pipeTo(
    new WritableStream({
      write(data) {
        console.log(data);
      },
    })
  );

  const installExitCode =
    await installProcess.exit;

  if (installExitCode !== 0) {
    throw new Error("npm install failed");
  }

  console.log("Starting Vite...");

  const devProcess = await webcontainer.spawn(
    "npm",
    ["run", "dev"]
  );

  devProcess.output.pipeTo(
    new WritableStream({
      write(data) {
        console.log(data);
      },
    })
  );

  return new Promise<string>((resolve) => {

    webcontainer.on(
      "server-ready",
      (_port, url) => {

        console.log("Preview URL:", url);

        resolve(url);

      }
    );

  });

}