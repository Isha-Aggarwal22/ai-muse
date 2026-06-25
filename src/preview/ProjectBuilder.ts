type Project = {
    files: Record<string, string>;
  };
  
  export function buildProjectFileSystem(project: Project) {
    const fileSystem: any = {};
  
    for (const [path, content] of Object.entries(project.files)) {
      const parts = path.split("/");
  
      let current = fileSystem;
  
      for (let i = 0; i < parts.length; i++) {
        const part = parts[i];
  
        if (i === parts.length - 1) {
          current[part] = {
            file: {
              contents: content,
            },
          };
        } else {
          current[part] ??= {
            directory: {},
          };
  
          current = current[part].directory;
        }
      }
    }
  
    return fileSystem;
  }