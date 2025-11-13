import { AppSidebar } from "@/components/app-sidebar";
import { ChartAreaInteractive } from "@/components/chart-area-interactive";
/* import { DataTable } from "@/components/data-table";
 */ import { SectionCards } from "@/components/section-cards";
import { SiteHeader } from "@/components/site-header";
import { SidebarInset, SidebarProvider } from "@/components/ui/sidebar";
import { graphql, useLazyLoadQuery } from "react-relay";

/* import data from "./data.json";
 */

const TransactionsQuery = graphql`
  query AppQuery {
    transactions(first: 10) @connection(key: "Dashboard_transactions") {
      edges {
        node {
          id
          amount
          sender {
            id
            balance
          }
          receiver {
            id
            balance
          }
          createdAt
        }
      }
    }
  }
`;
export default function Dashboard() {
  const data = useLazyLoadQuery(TransactionsQuery, {});

  console.log(data);

  return (
    <SidebarProvider
      style={
        {
          "--sidebar-width": "calc(var(--spacing) * 72)",
          "--header-height": "calc(var(--spacing) * 12)",
        } as React.CSSProperties
      }
    >
      <AppSidebar variant="inset" />
      <SidebarInset>
        <SiteHeader />
        <div className="flex flex-1 flex-col">
          <div className="@container/main flex flex-1 flex-col gap-2">
            <div className="flex flex-col gap-4 py-4 md:gap-6 md:py-6">
              <SectionCards />
              <div className="px-4 lg:px-6">
                <ChartAreaInteractive />
              </div>
              {/*               <DataTable data={data} />
               */}{" "}
            </div>
          </div>
        </div>
      </SidebarInset>
    </SidebarProvider>
  );
}
