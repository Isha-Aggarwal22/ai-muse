export function ApiArtifact({
    artifact,
  }: {
    artifact: any;
  }) {
    return (
      <div className="space-y-3">
        <h3 className="font-semibold text-base">
          {artifact.title}
        </h3>
  
        <table className="w-full border rounded-lg overflow-hidden">
          <thead>
            <tr className="border-b">
              <th className="p-2 text-left">
                Method
              </th>
  
              <th className="p-2 text-left">
                Path
              </th>
  
              <th className="p-2 text-left">
                Name
              </th>
            </tr>
          </thead>
  
          <tbody>
            {artifact.apis?.map(
              (api: any, index: number) => (
                <tr
                  key={index}
                  className="border-b"
                >
                  <td className="p-2">
                    {api.method}
                  </td>
  
                  <td className="p-2 font-mono">
                    {api.path}
                  </td>
  
                  <td className="p-2">
                    {api.name}
                  </td>
                </tr>
              )
            )}
          </tbody>
        </table>
      </div>
    );
  }