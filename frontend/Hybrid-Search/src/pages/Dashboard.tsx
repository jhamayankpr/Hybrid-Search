import { useEffect, useState } from "react";

export default function Dashboard(){

  const [metrics,setMetrics] = useState("");

  useEffect(()=>{

    fetch("http://localhost:8000/metrics")
      .then(r=>r.text())
      .then(setMetrics);

  },[]);

  return(
    <div className="p-8">

      <h1 className="text-2xl font-bold">
        KPI Dashboard
      </h1>

      <pre className="mt-4 bg-gray-100 p-4">
        {metrics}
      </pre>

    </div>
  )
}